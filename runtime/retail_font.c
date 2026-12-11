/* Lossless, bounded Hangul glyph paging for the retail Xbox's 64 MiB RAM.
 * Original Japanese glyphs remain in FONT.CG. No save fields are changed. */
typedef unsigned char u8;
typedef unsigned int u32;
#include "retail_codec/puff.h"
#include "retail_font_data.h"

#define GLYPH_COUNT 11223u
#define GLYPH_BYTES 144u
#define BLOCK_GLYPHS 32u
#define CACHE_COUNT 256u
static u8 block_pixels[BLOCK_GLYPHS*GLYPH_BYTES];
static u8 glyph_cache[CACHE_COUNT][GLYPH_BYTES];
/* 0 is empty, a valid cache key is glyph index+1. */
static u32 cache_keys[CACHE_COUNT],next_slot,block_valid,block_key;
volatile u32 retail_font_debug[8];

void *memset(void *p,int value,unsigned int n){u8 *b=p;while(n--)*b++=(u8)value;return p;}

u32 retail_glyph_address(u32 id){
    u32 glyph,group,slot;unsigned long dstlen,srclen;
    id&=0x3fff;
    if(id<0x1000 || id>=0x1000+GLYPH_COUNT){
        if(id>=3639)id=0;
        return *(volatile u32*)0x241e6c+id*GLYPH_BYTES;
    }
    glyph=id-0x1000;retail_font_debug[0]++;
    for(slot=0;slot<CACHE_COUNT;slot++)if(cache_keys[slot]==glyph+1){
        retail_font_debug[1]++;return (u32)glyph_cache[slot];
    }
    group=glyph/BLOCK_GLYPHS;
    if(!block_valid || block_key!=group){
        const struct RetailFontBlock *b=&retail_blocks[group];
        dstlen=b->output_bytes;srclen=b->input_bytes;
        if(dstlen>sizeof(block_pixels) || puff(block_pixels,&dstlen,b->data,&srclen)!=0 ||
           dstlen!=b->output_bytes || srclen!=b->input_bytes){
            retail_font_debug[3]++;return *(volatile u32*)0x241e6c;
        }
        block_valid=1;block_key=group;retail_font_debug[2]++;
    }
    slot=next_slot++%CACHE_COUNT;
    for(u32 i=0;i<GLYPH_BYTES;i++)glyph_cache[slot][i]=block_pixels[(glyph%BLOCK_GLYPHS)*GLYPH_BYTES+i];
    cache_keys[slot]=glyph+1;
    return (u32)glyph_cache[slot];
}
