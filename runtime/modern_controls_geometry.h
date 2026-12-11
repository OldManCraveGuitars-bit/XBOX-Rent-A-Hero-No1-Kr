/* Read-only MPK collision geometry, confirmed against the game's A217A camera
 * solver: floors are 64-byte quads, walls 44-byte extruded segments. */
static float dot3(const float *a,const float *b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static int in_triangle(const float *p,const float *a,const float *b,const float *c){
    float v[3],w[3],q[3],aa,ab,bb,aq,bq,den,u,t;int j;
    for(j=0;j<3;j++){v[j]=b[j]-a[j];w[j]=c[j]-a[j];q[j]=p[j]-a[j];}
    aa=dot3(v,v);ab=dot3(v,w);bb=dot3(w,w);aq=dot3(v,q);bq=dot3(w,q);den=aa*bb-ab*ab;
    if(den<0.0000001f)return 0;
    u=(bb*aq-ab*bq)/den;t=(aa*bq-ab*aq)/den;
    return u>=-0.002f&&t>=-0.002f&&u+t<=1.002f;
}
static float face_hit(const float *o,const float *delta,const float *normal,const float q[4][3],float radius,float best){
    float n[3],r[3],p[3],len,dist,velocity,sign,t;int j;
    len=sqrtf_m(dot3(normal,normal));if(!(len>0.01f&&len<100))return best;
    for(j=0;j<3;j++){n[j]=normal[j]/len;r[j]=o[j]-q[0][j];}
    dist=dot3(n,r);velocity=dot3(n,delta);sign=dist>=0?1.0f:-1.0f;
    if(sign*velocity>=-0.00001f)return best;
    t=(sign*radius-dist)/velocity;
    if(t>best||t>1)return best;
    if(t<0)t=0;
    for(j=0;j<3;j++)p[j]=o[j]+delta[j]*t-n[j]*sign*radius;
    if(!in_triangle(p,q[0],q[1],q[2])&&!in_triangle(p,q[0],q[2],q[3]))return best;
    return t;
}
float mc_sweep(const float *from,const float *to,float radius){
    u32 floors=U32(0x2dddb0),walls=U32(0x2dddb4),nf=U32(0x2dddbc),nw=U32(0x2dddc0),i;float d[3],q[4][3],n[3],best=1;int j,k;
    if(!(U32(0x2ddd9c)&0x40000000))return 1;
    for(j=0;j<3;j++)d[j]=to[j]-from[j];
    if(nf>8192||nw>8192)return 1;
    if(valid(floors,nf*64))for(i=0;i<nf;i++){
        u32 a=floors+i*64;
        if(U32(a)&0x40000000)continue;
        for(j=0;j<3;j++){n[j]=F32(a+4+j*4);for(k=0;k<4;k++)q[k][j]=F32(a+16+k*12+j*4);}
        best=face_hit(from,d,n,q,radius,best);
    }
    if(valid(walls,nw*44))for(i=0;i<nw;i++){
        u32 a=walls+i*44;
        if(U32(a)&0x40000000)continue;
        n[0]=F32(a+4);n[1]=0;n[2]=F32(a+8);
        for(j=0;j<3;j++){q[0][j]=F32(a+12+j*4);q[1][j]=F32(a+24+j*4);q[2][j]=q[1][j];q[3][j]=q[0][j];}
        q[2][1]+=F32(a+40);q[3][1]+=F32(a+36);
        best=face_hit(from,d,n,q,radius,best);
    }
    return best;
}
float mc_wall_sweep(const float *from,const float *to,float radius){
    u32 walls=U32(0x2dddb4),nw=U32(0x2dddc0),i;float d[3],q[4][3],n[3],lo,hi,v,best=1;int j,k,skip;
    if(!(U32(0x2ddd9c)&0x40000000)||nw>8192||!valid(walls,nw*44))return 1;
    for(j=0;j<3;j++)d[j]=to[j]-from[j];
    for(i=0;i<nw;i++){
        u32 a=walls+i*44;if(U32(a)&0x40000000)continue;
        for(j=0;j<3;j++){q[0][j]=F32(a+12+j*4);q[1][j]=F32(a+24+j*4);q[2][j]=q[1][j];q[3][j]=q[0][j];}
        q[2][1]+=F32(a+40);q[3][1]+=F32(a+36);
        /* Most room walls are entirely below the authored cutaway camera. */
        skip=0;
        for(j=0;j<3;j++){
            lo=hi=q[0][j];for(k=1;k<4;k++){v=q[k][j];if(v<lo)lo=v;if(v>hi)hi=v;}
            if((from[j]<lo-radius&&to[j]<lo-radius)||(from[j]>hi+radius&&to[j]>hi+radius)){skip=1;break;}
        }
        if(skip)continue;
        n[0]=F32(a+4);n[1]=0;n[2]=F32(a+8);
        best=face_hit(from,d,n,q,radius,best);
    }
    return best;
}
