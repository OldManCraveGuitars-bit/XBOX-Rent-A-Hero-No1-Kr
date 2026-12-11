/* Two transparent labels, private GBIX IDs. No shared game/font atlas writes. */
#include "modern_controls_toast_data.h"
struct ToastName{u32 filename,attributes,texture;};
struct ToastList{struct ToastName *names;u32 count;};
struct ToastSlot{u32 raw[8+32768/2],pointer;struct ToastName name;struct ToastList list;u32 loaded;};
static struct ToastSlot toast_slots[3];
static int toast_owned(int i) {
    u32 a=toast_slots[i].name.texture;
    if(!((a>=0x10000&&a<=0x3ffffbc)||(a>=0x80010000&&a<=0x83ffffbc)))return 0;
    return U32(a)==0x4d430001u+(u32)i&&U16(a+0x40)!=0;
}
static int toast_load(int i) {
    struct ToastSlot *s=&toast_slots[i];const u16 *src=toast_rle[i];u16 *dst=(u16*)&s->raw[8];u32 n=0;
    while(n<32768){u32 count=*src++;u16 value=*src++;if(!count||count>32768-n)return 0;while(count--){*dst++=value;n++;}}
    s->raw[0]=0x58494247;s->raw[1]=8;s->raw[2]=0x4d430001+i;s->raw[3]=0;
    s->raw[4]=0x54525650;s->raw[5]=65544;s->raw[6]=0xd02;s->raw[7]=(64<<16)|512;
    s->pointer=(u32)s->raw;s->name.filename=(u32)&s->pointer;s->name.attributes=0x40000000;s->name.texture=0xffffffff;
    s->list.names=&s->name;s->list.count=1;
    if(((int(*)(struct ToastName*))0xd3590)(&s->name)!=1||!toast_owned(i))return 0;
    s->loaded=1;return 1;
}
void mc_toast(void) {
    u8 ninja[0xa0],attr[16],vertices[0x60];float quad[8]={64,32,576,96,0,0,1,1},point[2];u32 began=0,color,alpha;
    int i=mc_state.encounter_on?1:0,marker=mc_project_target(point);
    if((!mc_state.toast_frames&&!marker)||!U32(0x341490))return;
    copy(ninja,(void*)0x285a18,sizeof(ninja));copy(attr,(void*)0x244240,sizeof(attr));copy(vertices,(void*)0x371460,sizeof(vertices));
    if(!U32(0x285a48)){((void(*)(u32))0xd27d0)(1);if(!U32(0x285a48))goto restore;began=1;}
    if(mc_state.toast_frames){
        if(!toast_slots[i].loaded||!toast_owned(i)){if(!toast_load(i))goto restore;}
        ((void(*)(struct ToastList*))0xd3280)(&toast_slots[i].list);
        ((int(*)(u32,int))0xd0010)(toast_slots[i].name.texture,16);
        alpha=mc_state.toast_frames<30?mc_state.toast_frames*255/30:255;color=(alpha<<24)|0xffffff;
        ((void(*)(int,u32))0xd3210)(0,color);
        ((void(*)(float*,float))0xd2890)(quad,65535.0f);mc_state.toasts++;
    }
    if(marker){
        if(!toast_slots[2].loaded||!toast_owned(2)){if(!toast_load(2))goto restore;}
        quad[0]=point[0]-MC_MARKER_SIZE*0.5f;quad[1]=point[1]-MC_MARKER_SIZE*0.5f;
        quad[2]=quad[0]+MC_MARKER_SIZE;quad[3]=quad[1]+MC_MARKER_SIZE;
        quad[4]=0;quad[5]=0;quad[6]=32.0f/512;quad[7]=32.0f/64;
        ((void(*)(struct ToastList*))0xd3280)(&toast_slots[2].list);
        ((int(*)(u32,int))0xd0010)(toast_slots[2].name.texture,16);
        ((void(*)(int,u32))0xd3210)(0,0xffffffff);
        ((void(*)(float*,float))0xd2890)(quad,65535.0f);mc_extra.marker_draws++;
    }
restore:
    if(began)((void(*)(void))0xd2830)();
    copy((void*)0x371460,vertices,sizeof(vertices));copy((void*)0x244240,attr,sizeof(attr));copy((void*)0x285a18,ninja,sizeof(ninja));
}
