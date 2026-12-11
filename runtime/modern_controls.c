/* Local gameplay experiment. All addresses belong to the verified JP Xbox XBE.
 * No save-format changes, shared texture edits, or emulator-specific input API.
 */
typedef unsigned char u8;
typedef unsigned short u16;
typedef short s16;
typedef unsigned int u32;
#define U32(a) (*(volatile u32 *)(a))
#define S32(a) (*(volatile int *)(a))
#define U16(a) (*(volatile u16 *)(a))
#define U8(a) (*(volatile u8 *)(a))
#define F32(a) (*(volatile float *)(a))
#define DPAD 0xf0u
#define LT 0x20000u
#define WHITE 0x100u
#include "modern_controls_config.h"

/* Public, versioned debugger state. Never serialized into the user's save. */
struct State {
    u32 magic,frames,previous_raw,previous_held,connected,hero,map;
    u32 sprint,sprint_moved,dash_frames,last_direction;
    int target,switch_latch;
    u32 encounter_on,toast_frames,camera_mode,camera_active;
    float yaw,pitch;
    u32 inputs,cameras,locks,random_blocked,toasts;
};
volatile struct State mc_state={.magic=0x4d433031,.target=-1,.encounter_on=1};
static float view[16];
struct Extra {
    float magnitude;int movement_angle;u32 analog_active,physical_dpad;
    u32 collisions;float collision_fraction,camera_distance;u32 camera_distance_valid;
    u32 marker_visible;float marker_x,marker_y;u32 marker_draws,steer_calls,aim_calls;
    float forward_x,forward_z;u32 forward_valid;
};
volatile struct Extra mc_extra;
struct CameraState {
    u32 valid,hero,map,mode,camera;
    float focus[3],yaw,horizontal,eye_y,safe_fraction;
    u32 blocked,updates,indoor;
    float native_distance,render_distance;
    float tilt_horizontal,tilt_height,tilt_pitch;
};
volatile struct CameraState mc_camera_state;

static void copy(void *d,const void *s,u32 n) {u8 *a=d;const u8 *b=s;while(n--)*a++=*b++;}
static float absf(float a) {return a<0?-a:a;}
static float sqrtf_m(float a) {float r;__asm__("fsqrt":"=t"(r):"0"(a));return r;}
static float atan2_m(float y,float x) {float r;__asm__("fpatan":"=t"(r):"0"(x),"u"(y):"st(1)");return r;}
static void sincos_m(float a,float *s,float *c) {float ss,cc;__asm__("fsincos":"=t"(cc),"=u"(ss):"0"(a));*s=ss;*c=cc;}
static float clamp(float v,float lo,float hi) {return v<lo?lo:v>hi?hi:v;}
/* Title heaps live at 0x0C000000, independently of physical RAM size. */
static int valid(u32 a,u32 n) {return a>=0x10000&&a<=0x0fffffff-n;}
#include "modern_controls_geometry.h"
/* 0x2E1040 identifies Story/Battle MODE, not field/combat. Story battles
 * retain mode 0x10 and switch 0x2DD064 to 1 (native main loop 0x71A6A).
 * Native hero battle input accepts controls only in battle phase 3, at
 * 0x5720F..0x57244. Field dialogue/event flags are not battle input gates. */
static int battle(void) {return U32(0x2dd064)==1;}
static int gameplay(void) {
    u32 h=U32(0x2e2764),m=U32(0x2e1040);
    if((m!=0x10&&m!=0x20)||!valid(h,0x2800)||!U32(h+8)||
       (U32(0x2dd068)&4)||(U32(0x2e1050)&0x10000008))return 0;
    /* 0x08000000 only inhibits START/pause in native 0x6A35A..0x6A3D4.
       A23 also uses it while field input remains legal. It must not disable
       analog-to-D-pad input or repeatedly discard the player's camera orbit.
       Actual pause, dialogue, transition and battle-phase gates stay below. */
    if(battle())return U16(0x2dd31c)==3;
    return m==0x10&&!U32(0x2dd064)&&!U32(0x2dd300)&&
        !(U32(0x2f524c)&0x10)&&!U32(0x2f5274)&&!U32(0x2f5278);
}
static int alive(int i) {
    u32 b=U32(0x2e9954),a=b+(u32)i*0x2800;
    if(i<8||i>=16||!valid(b,0x2800*16)||!(U32(0x2e1ed0)&(1u<<i))||
       !(U32(0x2e1ed4)&(1u<<i))||!U32(a+8))return 0;
    return !(U32(a+0x800)&0x04000000)&&!(U32(a+0x80c)&0x20);
}
static int eligible(int i){
    /* The native selector temporarily rejects downed/thrown enemies. Keep a
       camera lock through those states, but do not force an attack commit. */
    return alive(i)&&!(U32(U32(0x2e9954)+(u32)i*0x2800+0x800)&0x00c00000);
}
static int nearest(void) {
    int i,best=-1;float score=1e20f;u32 h=U32(0x2e2764),b=U32(0x2e9954);
    for(i=8;i<16;i++)if(alive(i)) {
        u32 a=b+i*0x2800;float x=F32(a+0x310)-F32(h+0x310),z=F32(a+0x318)-F32(h+0x318),d=x*x+z*z;
        if(d<score){score=d;best=i;}
    }
    return best;
}
static int next_target(int direction) {
    int i,best=-1;float score=7;u32 h=U32(0x2e2764),b=U32(0x2e9954),t=b+mc_state.target*0x2800;
    float base=atan2_m(F32(t+0x310)-F32(h+0x310),F32(t+0x318)-F32(h+0x318));
    for(i=8;i<16;i++)if(i!=mc_state.target&&alive(i)) {
        u32 a=b+i*0x2800;
        float angle=(atan2_m(F32(a+0x310)-F32(h+0x310),F32(a+0x318)-F32(h+0x318))-base)*direction;
        while(angle<=0)angle+=6.283185307f;
        if(angle<score){score=angle;best=i;}
    }
    return best<0?mc_state.target:best;
}
static int ninja_angle(float x,float z){return (int)(atan2_m(-x,-z)*10430.37835047f)&65535;}
static float camera_axis(int v){float a=absf((float)v);return a<=MC_RIGHT_DEADZONE?0:(v<0?-1:1)*clamp((a-MC_RIGHT_DEADZONE)/(127-MC_RIGHT_DEADZONE),0,1);}
void mc_face_angle(u32 h,int angle){
    float s,c,px=F32(h+0x310),pz=F32(h+0x318),x=F32(h+0xe0)-px,z=F32(h+0xe8)-pz;
    int delta=(s16)(angle-S32(h+0x114));
    /* Native 0x4C77D/0x394C5 rotate the animation origin around the CURRENT
       rendered root when changing yaw. During a run, +E0 is not +310: setting
       only +114 rotates the accumulated animation displacement and teleports
       the body on its next pose update. Counter-rotate the origin exactly as
       the native turn routines do; rendered position and root-motion length
       stay fixed. Never pivot around the enemy or change root Y. */
    if(!(px>-100000&&px<100000&&pz>-100000&&pz<100000&&x>-1000&&x<1000&&z>-1000&&z<1000))return;
    if(delta){
        sincos_m((float)delta*0.00009587379924f,&s,&c);
        F32(h+0xe0)=px+x*c+z*s;F32(h+0xe8)=pz+z*c-x*s;
    }
    U32(h+0x114)=(u16)angle;U16(h+0x85e)=(u16)angle;
}
void mc_input(void) {
    u32 pad=U32(0x2e1600),raw=0,pressed,held,managed=DPAD|WHITE|LT,h=U32(0x2e2764),map=U32(0x2e2a34)*0x10000+U32(0x2e2a40);
    int source=S32(0x266e08),rx,direction=0;u32 dirs=0;float lx,ly,length,heading;static const u32 sectors[8]={0x10,0x90,0x80,0xa0,0x20,0x60,0x40,0x50};
    mc_state.frames++;
    if(source<0||source>3||!valid(pad,52)) {
        mc_state.connected=0;mc_state.previous_raw=0;mc_state.sprint=0;mc_state.target=-1;mc_state.camera_active=0;mc_camera_state.valid=0;mc_extra.analog_active=0;mc_extra.marker_visible=0;return;
    }
    raw=U16(0x376424+source*22);pressed=raw&~mc_state.previous_raw;mc_state.previous_raw=raw;
    held=U32(pad+8);
    if(!mc_state.connected){mc_state.previous_held=held;mc_state.connected=1;pressed=0;}
    if(h!=mc_state.hero||map!=mc_state.map) {
        mc_state.hero=h;mc_state.map=map;mc_state.sprint=0;mc_state.sprint_moved=0;mc_state.target=-1;mc_state.camera_active=0;mc_state.yaw=0;mc_state.pitch=0;
        mc_extra.camera_distance_valid=0;mc_extra.forward_valid=0;mc_camera_state.valid=0;
    }
    if(mc_state.toast_frames)mc_state.toast_frames--;
    if(!gameplay()) {
        mc_state.sprint=0;mc_state.sprint_moved=0;mc_state.dash_frames=0;mc_state.target=-1;
        mc_state.previous_held=held;mc_state.last_direction=0;mc_state.switch_latch=0;return;
    }
    mc_state.inputs++;
    lx=*(s16*)(pad+0x1c);ly=*(s16*)(pad+0x1e);length=sqrtf_m(lx*lx+ly*ly);
    mc_extra.physical_dpad=held&DPAD;mc_extra.analog_active=0;mc_extra.magnitude=0;
    if(length>MC_LEFT_DEADZONE*(mc_state.last_direction?0.8f:1.0f)){
        float angle=atan2_m(lx,ly);int sector=(int)((angle+6.675884389f)/0.785398163f)&7;
        dirs=sectors[sector];mc_extra.magnitude=clamp((length-MC_LEFT_DEADZONE)/(127-MC_LEFT_DEADZONE),0,1);
        mc_extra.analog_active=!mc_extra.physical_dpad;
        heading=valid(U32(0x2e10cc),0xbc)?(float)S32(U32(0x2e10cc)+0x4c):0;
        if(mc_extra.forward_valid)heading=(float)ninja_angle(mc_extra.forward_x,mc_extra.forward_z);
        mc_extra.movement_angle=((int)(heading-angle*10430.37835047f))&65535;
        /* Combat consumes these exact D-pad octants through native 0x50C69.
           Do not collapse them to UP or override native combat root motion. */
    }
    if(pressed&0x40){mc_state.sprint=1;mc_state.sprint_moved=0;mc_state.dash_frames=0;}
    if(dirs)mc_state.sprint_moved=1;
    else if(mc_state.sprint_moved){mc_state.sprint=0;mc_state.sprint_moved=0;mc_state.dash_frames=0;}
    mc_state.last_direction=dirs;
    if(mc_state.sprint&&dirs) {
        mc_state.dash_frames++;
        /* Combat uses the game's own double-tap history. One release between
           the initial and sustained press requests that native dash action. */
        if(battle()&&mc_state.dash_frames==4)dirs=0;
        if(!battle())held|=LT;
    }
    /* Physical D-pad takes precedence on each axis, preventing opposites. */
    if(held&0xc0)dirs&=~0xc0u;if(held&0x30)dirs&=~0x30u;
    held|=dirs;
    if(U32(pad+0x10)&WHITE){mc_state.encounter_on^=1;mc_state.toast_frames=150;}
    held&=~WHITE;
    if(!battle())mc_state.target=-1;
    else {
        if(mc_state.target>=0&&!alive(mc_state.target))mc_state.target=-1;
        if(pressed&0x80){mc_state.target=mc_state.target>=0?-1:nearest();if(mc_state.target>=0)mc_state.locks++;}
        rx=*(s16*)(pad+0x20);
        if(rx>72)direction=1;else if(rx<-72)direction=-1;
        if(absf((float)rx)<36)mc_state.switch_latch=0;
        if(mc_state.target>=0&&direction&&!mc_state.switch_latch){mc_state.target=next_target(direction);mc_state.switch_latch=direction;}
    }
    U32(pad+8)=held;
    U32(pad+0xc)=(U32(pad+0xc)&~managed)|(~held&managed);
    U32(pad+0x10)=(U32(pad+0x10)&~managed)|((held&~mc_state.previous_held)&managed);
    U32(pad+0x14)=(U32(pad+0x14)&~managed)|((mc_state.previous_held&~held)&managed);
    mc_state.previous_held=held;
    /* Direction-only lock: rotate on an explicit attack press. Never pass the
       private lock to native attack-target/spacing state: some native attack
       scripts reposition relative to that pointer. Compensate the animation
       origin when turning, preserving displayed position and native motion. */
    if(battle()&&mc_state.target>=0&&eligible(mc_state.target)&&!U16(h+0x858)&&
       (U32(pad+0x10)&0x606u)){
        u32 t=U32(0x2e9954)+mc_state.target*0x2800;
        int angle=ninja_angle(F32(t+0x310)-F32(h+0x310),F32(t+0x318)-F32(h+0x318));
        mc_face_angle(h,angle);mc_extra.aim_calls++;
    }
}
void mc_field_heading(void){
    u32 h=U32(0x2e2764);
    if(gameplay()&&!battle()&&mc_extra.analog_active&&!mc_extra.physical_dpad){U32(h+0x120)=mc_extra.movement_angle;mc_extra.steer_calls++;}
}
int mc_random(void) {
    if(!mc_state.encounter_on){mc_state.random_blocked++;return 0;}
    return ((int(*)(void))0x63480)();
}
int mc_dash_test(int mode) {
    if(mode==2&&mc_state.sprint&&mc_state.last_direction&&gameplay())return 1;
    return ((int(*)(int))0xa8a4a)(mode);
}
#include "modern_controls_camera.h"
int mc_project_target(float *screen){
    u32 a;float p[3],camera[3],x,y,z,width,height;const float *m=(const float*)0x375b20;
    mc_extra.marker_visible=0;
    if(!gameplay()||!battle()||mc_state.target<0||!alive(mc_state.target))return 0;
    a=U32(0x2e9954)+mc_state.target*0x2800;
    p[0]=F32(a+0x310);p[1]=F32(a+0x314)+0.25f;p[2]=F32(a+0x318);
    x=p[0]*m[0]+p[1]*m[4]+p[2]*m[8]+m[12];
    y=p[0]*m[1]+p[1]*m[5]+p[2]*m[9]+m[13];
    z=p[0]*m[2]+p[1]*m[6]+p[2]*m[10]+m[14];
    if(!(z>0.15f&&z<500))return 0;
    width=F32(0x371928);height=F32(0x37192c);if(width<320||width>4096||height<240||height>2160)return 0;
    x=width*0.5f+x/z*F32(0x3719e0)*width*0.5f;
    y=height*0.5f+y/z*F32(0x3719f4)*height*0.5f;
    if(!(x>16&&x<width-16&&y>16&&y<height-16))return 0;
    camera[0]=F32(0x3719c0);camera[1]=F32(0x3719c4);camera[2]=F32(0x3719c8);
    if(mc_sweep(camera,p,0.02f)<0.97f)return 0;
    screen[0]=x;screen[1]=y;mc_extra.marker_x=x;mc_extra.marker_y=y;mc_extra.marker_visible=1;return 1;
}

#include "modern_controls_toast.h"
