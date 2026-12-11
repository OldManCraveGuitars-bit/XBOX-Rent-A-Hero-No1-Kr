/* Read-only, synchronous Xbox kernel I/O for infrequent lyric-frame loads.
 * The bitmap RLE bytes live on the disc instead of permanently consuming RAM.
 * No movie/audio data, cache drive or save file is written. */
#include "retail_song_io_config.h"
struct RetailAnsi {u16 length,maximum;u32 buffer;};
struct RetailAttr {u32 root,name,attributes;};
struct RetailStatus {u32 status,information;};
typedef int (__attribute__((stdcall)) *RetailOpen)(u32*,u32,struct RetailAttr*,struct RetailStatus*,u32,u32);
typedef int (__attribute__((stdcall)) *RetailRead)(u32,u32,u32,u32,struct RetailStatus*,void*,u32,const u32*);
typedef int (__attribute__((stdcall)) *RetailClose)(u32);
static u32 retail_song_file;
static u16 retail_song_rle[RETAIL_SONG_MAX_WORDS];
volatile u32 retail_song_io_debug[8];

static int retail_read_at(void *buffer,u32 size,u32 offset){
    u32 where[2]={offset,0};struct RetailStatus io={0,0};
    int status=((RetailRead)(*(volatile u32*)RETAIL_NT_READ))
        (retail_song_file,0,0,0,&io,buffer,size,where);
    retail_song_io_debug[1]++;
    if(status<0 || io.status || io.information!=size){retail_song_io_debug[3]++;return 0;}
    return 1;
}
static const u16 *retail_song_read(const struct SongImage *image){
    static const char path[]="\\??\\D:\\KR_SONG.BIN";
    u32 offset=(u32)image->rle;
    if(!image->words || (image->words&1) || image->words>RETAIL_SONG_MAX_WORDS ||
       offset<32 || offset>RETAIL_SONG_FILE_BYTES-image->words*2)return 0;
    if(!retail_song_file){
        struct RetailAnsi name={sizeof(path)-1,sizeof(path),(u32)path};
        struct RetailAttr attr={0,(u32)&name,0x40};struct RetailStatus io={0,0};u32 header[4];
        int status=((RetailOpen)(*(volatile u32*)RETAIL_NT_OPEN))
            (&retail_song_file,0x100001,&attr,&io,1,0x60);
        retail_song_io_debug[0]++;
        if(status<0 || !retail_song_file){retail_song_file=0;retail_song_io_debug[2]++;return 0;}
        if(!retail_read_at(header,16,0) || header[0]!=0x4753524b || header[1]!=1 ||
           header[2]!=43 || header[3]!=RETAIL_SONG_FILE_BYTES){
            ((RetailClose)(*(volatile u32*)RETAIL_NT_CLOSE))(retail_song_file);
            retail_song_file=0;return 0;
        }
    }
    if(!retail_read_at(retail_song_rle,image->words*2,offset))return 0;
    return retail_song_rle;
}
