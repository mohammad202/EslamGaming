/* stormy night: clouds, moon and mountain ridges in one shader */
const sky=new T.Mesh(new T.SphereGeometry(900,40,24),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{t:{value:0},c:{value:new T.Color(1,1,1)},f:{value:sc.fog.color}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;uniform float t;uniform vec3 c,f;
float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}float n(vec2 p){vec2 i=floor(p),q=fract(p);q=q*q*(3.-2.*q);return mix(mix(h(i),h(i+vec2(1,0)),q.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),q.x),q.y);}
float fb(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=p*2.03+7.1;a*=.5;}return v;}
void main(){vec3 v=normalize(d),m=normalize(vec3(-.42,.34,.84));float y=v.y;vec3 hz=pow(f,vec3(.4545));vec3 s=mix(hz*1.05,vec3(.055,.085,.145),smoothstep(0.,.5,y));
 float a=acos(clamp(dot(v,m),-1.,1.));vec3 X=normalize(cross(vec3(0,1,0),m)),Y=cross(m,X);vec2 q=vec2(dot(v,X),dot(v,Y))/.085;float disc=smoothstep(1.,.965,length(q))*step(0.,dot(v,m));
 vec2 u=v.xz/(max(y,0.)+.22);float cl=fb(u*1.25+vec2(t*.006,0.)),c2=fb(u*2.6-vec2(t*.009,3.)),k=smoothstep(.40,.74,cl*.72+c2*.34);
 float halo=exp(-a*4.2)*.5+exp(-a*15.)*.45;vec3 mo=vec3(.96,.96,.92)*(.74+.26*smoothstep(.25,.62,fb(q*2.1+4.)))*(1.-.10*dot(q,q));
 vec3 cc=mix(vec3(.11,.145,.21),vec3(.40,.48,.60),clamp(cl*c2*1.5,0.,1.))+vec3(.62,.70,.82)*halo*(.35+c2*.8);s+=vec3(.40,.50,.66)*halo*.7;s=mix(s,cc,k*.72*smoothstep(-.02,.14,y));s=mix(s,mo,disc*(1.-k*.35));
 float z=atan(v.x,v.z);for(int i=0;i<3;i++){float g=float(i),w=z*(5.+g*3.)+g*11.;float r=(.125-.034*g)*(.45+.9*fb(vec2(cos(z)*(2.2+g)+g*9.,sin(z)*(2.2+g))))+.012*n(vec2(w*6.,g));s=mix(s,mix(hz*.86,vec3(.045,.075,.105),.25+.27*g),smoothstep(-.0025,.0025,r-y));}
 s=mix(s,hz*.9,smoothstep(.045,-.03,y)*.8);gl_FragColor=vec4(s*c,1.);}`}));sc.add(sky);SKYM={color:sky.material.uniforms.c.value};sky.frustumCulled=false;
