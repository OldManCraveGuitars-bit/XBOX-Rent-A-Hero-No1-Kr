/* Native-framing camera. The game's +0x34 focus uses terrain height (+0xE4),
 * not the animated torso at actor+0x314. Keep the authored height/distance;
 * manual input adds a limited orbit without camera zoom or hard fallbacks. */
static float wrap_angle(float a){while(a>3.141592654f)a-=6.283185307f;while(a< -3.141592654f)a+=6.283185307f;return a;}
static float approach(float a,float b,float alpha,float step){return a+clamp((b-a)*alpha,-step,step);}
static void orbit_point(float *p,const float *focus,float az,float horizontal,float height,float pitch){
    float s,c,sp,cp; sincos_m(az,&s,&c);sincos_m(pitch,&sp,&cp);
    p[0]=focus[0]+(horizontal*cp-height*sp)*s;
    p[1]=focus[1]+height*cp+horizontal*sp;
    p[2]=focus[2]+(horizontal*cp-height*sp)*c;
}
static float camera_safe_orbit(const float *focus,const float *native,float az,float horizontal,float height,float yaw,float offset_h,float offset_y){
    float previous[3],next[3],fraction,t;int i,steps=(int)(absf(yaw)/0.174532925f)+1,vertical=(int)(absf(offset_y)/0.15f)+1;
    if(absf(yaw)<0.00001f&&absf(offset_h)<0.00001f&&absf(offset_y)<0.00001f)return 1;
    if(vertical>steps)steps=vertical;if(steps>20)steps=20;
    copy(previous,native,12);
    /* Follow the orbit arc at the native distance. Walls restrict rotation;
       invisible floor/ceiling collision planes never push this camera in. */
    for(i=1;i<=steps;i++){
        t=(float)i/(float)steps;orbit_point(next,focus,az+yaw*t,horizontal+offset_h*t,height+offset_y*t,0);
        fraction=mc_wall_sweep(previous,next,MC_CAMERA_RADIUS);
        if(fraction<0.999f)return ((float)(i-1)+clamp(fraction-0.05f,0,1))/(float)steps;
        copy(previous,next,12);
    }
    return 1;
}
void mc_camera(float *native){
    u32 pad=U32(0x2e1600),mode=U32(0x2dd06c),h=U32(0x2e2764),cam=U32(0x2e10cc),map=U32(0x2e2a34)*0x10000+U32(0x2e2a40);
    float focus[3],delta[3],dx,dy,dz,horizontal,height,native_distance,base_yaw,rx,ry,safe,yaw_goal,pitch_limit,sp,cp,ey,rad,n;int j,locked=mc_state.target>=0&&alive(mc_state.target);
    if(mc_state.target>=0&&!locked)mc_state.target=-1;
    if(!gameplay()||!valid(pad,52)||!valid(cam,0xbc)||!mode||mode>3||(!battle()&&mode!=1))goto reset;
    for(j=0;j<3;j++){
        focus[j]=F32(cam+0x34+j*4);
        if(!(focus[j]>-100000&&focus[j]<100000&&native[j]>-100000&&native[j]<100000))goto reset;
    }
    dx=native[0]-focus[0];dy=native[1]-focus[1];dz=native[2]-focus[2];
    horizontal=sqrtf_m(dx*dx+dz*dz);height=dy;native_distance=sqrtf_m(horizontal*horizontal+dy*dy);
    if(!(horizontal>0.05f&&native_distance>0.25f&&native_distance<500))goto reset;
    base_yaw=atan2_m(dx,dz);
    if(!mc_camera_state.valid||mc_camera_state.hero!=h||mc_camera_state.map!=map||mc_camera_state.mode!=mode||mc_camera_state.camera!=cam){
        mc_camera_state.valid=1;mc_camera_state.hero=h;mc_camera_state.map=map;mc_camera_state.mode=mode;mc_camera_state.camera=cam;
        for(j=0;j<3;j++)mc_camera_state.focus[j]=focus[j];
        mc_camera_state.yaw=base_yaw;mc_camera_state.horizontal=horizontal;mc_camera_state.eye_y=native[1];
        mc_camera_state.tilt_horizontal=0;mc_camera_state.tilt_height=0;mc_camera_state.tilt_pitch=0;
        mc_state.camera_mode=mode;mc_state.camera_active=0;mc_state.yaw=0;mc_state.pitch=0;
    }
    /* A real map/teleport cut belongs to the original camera, not a long pan. */
    for(j=0;j<3;j++)delta[j]=focus[j]-mc_camera_state.focus[j];
    if(dot3(delta,delta)>144)goto reset;
    mc_camera_state.indoor=!(U32(0x2ddd9c)&0x08000000);
    pitch_limit=mc_camera_state.indoor?MC_INDOOR_PITCH_LIMIT:MC_PITCH_LIMIT;
    /* Reverse manual camera axes only. Target switching remains right/left. */
    rx=-camera_axis(*(s16*)(pad+0x20));ry=-camera_axis(*(s16*)(pad+0x22));
    if(!locked&&(rx||ry)){
        mc_state.yaw=wrap_angle(mc_state.yaw+rx*MC_YAW_SPEED);
        mc_state.pitch=clamp(mc_state.pitch-ry*MC_PITCH_SPEED,-pitch_limit,pitch_limit);
        mc_state.camera_active=1;
    }
    if(locked)mc_state.camera_active=1;
    if(!mc_state.camera_active){
        /* Keep the exact authored view until the player requests control. */
        for(j=0;j<3;j++)mc_camera_state.focus[j]=focus[j];
        mc_camera_state.yaw=base_yaw;mc_camera_state.horizontal=horizontal;mc_camera_state.eye_y=native[1];goto original;
    }
    if(mc_camera_state.indoor)mc_state.yaw=clamp(mc_state.yaw,-MC_INDOOR_YAW_LIMIT,MC_INDOOR_YAW_LIMIT);
    mc_state.pitch=clamp(mc_state.pitch,-pitch_limit,pitch_limit);
    if(absf(mc_state.pitch-mc_camera_state.tilt_pitch)>0.000001f){
        sincos_m(mc_state.pitch,&sp,&cp);
        mc_camera_state.tilt_horizontal=horizontal*(cp-1)-height*sp;
        mc_camera_state.tilt_height=height*(cp-1)+horizontal*sp;
        mc_camera_state.tilt_pitch=mc_state.pitch;
    }
    safe=camera_safe_orbit(focus,native,base_yaw,horizontal,height,mc_state.yaw,mc_camera_state.tilt_horizontal,mc_camera_state.tilt_height);
    if(safe<1){mc_state.yaw*=safe;mc_state.pitch*=safe;mc_camera_state.tilt_horizontal*=safe;mc_camera_state.tilt_height*=safe;mc_camera_state.tilt_pitch=mc_state.pitch;mc_camera_state.blocked++;mc_extra.collisions++;}
    mc_camera_state.safe_fraction=safe;
    yaw_goal=wrap_angle(base_yaw+mc_state.yaw);
    mc_camera_state.yaw=wrap_angle(mc_camera_state.yaw+clamp(wrap_angle(yaw_goal-mc_camera_state.yaw)*MC_TURN_ALPHA,-MC_TURN_STEP,MC_TURN_STEP));
    for(j=0;j<3;j++)mc_camera_state.focus[j]=approach(mc_camera_state.focus[j],focus[j],j==1?0.10f:MC_FOLLOW_ALPHA,j==1?0.04f:0.25f);
    /* Freeze a chosen tilt's height offset once the stick is released. Native
       horizontal follow distance varies while running; it must not pump Y. */
    rad=horizontal+mc_camera_state.tilt_horizontal;ey=native[1]+mc_camera_state.tilt_height;
    mc_camera_state.horizontal=approach(mc_camera_state.horizontal,rad,MC_FOLLOW_ALPHA,0.12f);
    /* Track native world height directly. A running animation cannot change
       this value through torso height or independently filtered orbit angles. */
    mc_camera_state.eye_y=approach(mc_camera_state.eye_y,ey,0.10f,0.06f);
    copy(view,native,64);orbit_point(view,(const float*)mc_camera_state.focus,mc_camera_state.yaw,mc_camera_state.horizontal,0,0);view[1]=mc_camera_state.eye_y;
    dx=mc_camera_state.focus[0]-view[0];dy=mc_camera_state.focus[1]-view[1];dz=mc_camera_state.focus[2]-view[2];n=sqrtf_m(dx*dx+dy*dy+dz*dz);
    if(!(n>0.1f&&n<1000))goto reset;
    view[3]=dx/n;view[4]=dy/n;view[5]=dz/n;
    /* FOV, near/far planes and roll stay exactly native. No zoom-to-wall,
       target-centered teleport, or switch at a distance threshold exists. */
    copy((void*)(cam+0x68),&view[3],12);
    mc_camera_state.native_distance=native_distance;mc_camera_state.render_distance=n;mc_camera_state.updates++;
    mc_extra.camera_distance=n;mc_extra.camera_distance_valid=1;mc_extra.collision_fraction=safe;
    mc_extra.forward_x=view[3];mc_extra.forward_z=view[5];mc_extra.forward_valid=1;
    mc_state.cameras++;((void(*)(float*))0xd11b0)(view);return;
reset:
    mc_camera_state.valid=0;mc_state.camera_active=0;mc_state.yaw=0;mc_state.pitch=0;
original:
    if(gameplay()){mc_extra.forward_x=native[3];mc_extra.forward_z=native[5];mc_extra.forward_valid=1;}
    ((void(*)(float*))0xd11b0)(native);
}
