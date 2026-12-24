// マニュアル図版の書き出し専用。scenes.json の各シーンを「モジュール」として登録し、Rack -t に撮らせる。
#include <rack.hpp>
#include <random>
#include <fstream>
using namespace rack;
plugin::Plugin* pi;
static std::string env(const char* k,const char*d){const char*v=getenv(k);return v?v:d;}
struct Sig{ std::string type="const"; double f=1,amp=5,off=0,ph=0,duty=0.5,t0=0,len=0; int ch=1; double p=0; std::mt19937 r{42}; float hold=0;
 Sig(){} Sig(json_t*j){auto s=json_string_value(json_object_get(j,"type")); if(s)type=s;
  auto g=[&](const char*k,double d){json_t*x=json_object_get(j,k);return x?json_number_value(x):d;};
  f=g("freq",1);amp=g("amp",5);off=g("offset",0);ph=g("phase",0);duty=g("duty",0.5);t0=g("start",0);len=g("len",0);ch=(int)g("channels",1);p=ph;}
 float next(double t,double dt){ if(t<t0&&type!="ramp")return off; double u0=t-t0; double v=0; std::uniform_real_distribution<double>u(-1,1);
  if(type=="const")v=amp; else if(type=="sine")v=amp*std::sin(2*M_PI*p); else if(type=="saw")v=amp*(2*p-1); else if(type=="tri")v=amp*(4*std::fabs(p-0.5)-1);
  else if(type=="square")v=p<duty?amp:-amp; else if(type=="gate")v=p<duty?amp:0; else if(type=="noise")v=amp*u(r);
  else if(type=="impulse")v=(t>=t0&&t<t0+dt*0.999)?amp:0;
  else if(type=="burst")v=(t>=t0&&t<t0+len)?amp*std::sin(2*M_PI*f*(t-t0)):0;
  else if(type=="decay"){ double ph2=(f>0?std::fmod(u0,1.0/f):u0); v=amp*std::exp(-ph2/std::max(len,1e-4))*std::sin(2*M_PI*duty*ph2);} // duty=音程Hz, len=減衰秒
  else if(type=="noisedecay"){ double ph2=(f>0?std::fmod(u0,1.0/f):u0); v=amp*std::exp(-ph2/std::max(len,1e-4))*u(r);}
  else if(type=="ramp")v=off+(amp-off)*std::min(1.0,std::max(0.0,(t-t0)/std::max(len,1e-6)))-off;
  p+=f*dt; p-=std::floor(p); return v+off; } };
static void findLights(widget::Widget*w,math::Vec o,json_t*a){ for(auto*c:w->children){ math::Vec q=o.plus(c->box.pos); if(auto*l=dynamic_cast<app::ModuleLightWidget*>(c)){ json_t*j=json_object(); json_object_set_new(j,"id",json_integer(l->firstLightId)); json_object_set_new(j,"x",json_real(q.x+c->box.size.x/2)); json_object_set_new(j,"y",json_real(q.y+c->box.size.y/2)); auto*li=l->getLightInfo(); json_object_set_new(j,"name",json_string(li?li->name.c_str():"")); json_array_append_new(a,j);} findLights(c,q,a);} }
static json_t* pos(widget::Widget*w,int id,const std::string&n,const std::string&d){ json_t*j=json_object(); json_object_set_new(j,"id",json_integer(id)); json_object_set_new(j,"name",json_string(n.c_str())); json_object_set_new(j,"description",json_string(d.c_str())); json_object_set_new(j,"x",json_real(w->box.pos.x+w->box.size.x/2)); json_object_set_new(j,"y",json_real(w->box.pos.y+w->box.size.y/2)); json_object_set_new(j,"w",json_real(w->box.size.x)); json_object_set_new(j,"h",json_real(w->box.size.y)); return j; }
struct SceneModel: plugin::Model { json_t* s; bool done=false;
 app::ModuleWidget* createModuleWidget(engine::Module*) override {
  auto* mo=plugin::getModel("Ambivalent-Instruments",json_string_value(json_object_get(s,"model")));
  if(!mo){WARN("no model"); return new app::ModuleWidget;}
  engine::Module* m=mo->createModule(); APP->engine->addModule(m); double sr=APP->engine->getSampleRate();
  if(json_t*d=json_object_get(s,"data")) m->dataFromJson(d);
  const char*k; json_t*v;
  json_object_foreach(json_object_get(s,"params"),k,v){ int i=-1; for(size_t n=0;n<m->paramQuantities.size();n++) if(m->paramQuantities[n]&&m->paramQuantities[n]->name==k)i=n; if(i<0&&isdigit(k[0]))i=atoi(k);
   if(i<0||i>=(int)m->params.size()){WARN("scene %s: param %s not found",slug.c_str(),k);continue;} m->params[i].setValue(json_number_value(v)); }
  std::map<int,Sig> sigs; json_object_foreach(json_object_get(s,"inputs"),k,v){ int i=-1; for(size_t n=0;n<m->inputInfos.size();n++) if(m->inputInfos[n]&&m->inputInfos[n]->name==k)i=n; if(i<0&&isdigit(k[0]))i=atoi(k);
   if(i<0||i>=(int)m->inputs.size()){WARN("scene %s: input %s not found",slug.c_str(),k);continue;} sigs[i]=Sig(v); m->inputs[i].channels=sigs[i].ch; }
  for(auto&o:m->outputs)o.channels=1;
  // オートメーション: [{"param":名前/番号,"t":秒,"value":値}]
  struct Au{int i;double t;float v;}; std::vector<Au> au; size_t ix; json_array_foreach(json_object_get(s,"automation"),ix,v){ json_t*pp=json_object_get(v,"param"); int i=-1; if(json_is_integer(pp))i=json_integer_value(pp); else for(size_t n=0;n<m->paramQuantities.size();n++) if(m->paramQuantities[n]&&m->paramQuantities[n]->name==json_string_value(pp))i=n; if(i>=0)au.push_back({i,json_number_value(json_object_get(v,"t")),(float)json_number_value(json_object_get(v,"value"))}); }
  double run=json_number_value(json_object_get(s,"run")); if(run<=0)run=0.05; double from=json_number_value(json_object_get(s,"captureFrom"));
  std::vector<float> cap; bool wantCap=json_is_true(json_object_get(s,"capture")); std::vector<int> capIn; for(auto&q:sigs)capIn.push_back(q.first);
  engine::Module::ProcessArgs a; a.sampleRate=sr;a.sampleTime=1/sr; int64_t N=run*sr;
  for(int64_t n=0;n<N;n++){ double t=n/sr; a.frame=n; for(auto&x:au) if(n==(int64_t)(x.t*sr)) m->params[x.i].setValue(x.v);
   for(auto&q:sigs){float y=q.second.next(t,1/sr); for(int c=0;c<q.second.ch;c++)m->inputs[q.first].setVoltage(y,c);} m->process(a);
   if(wantCap&&t>=from){ for(int i:capIn)cap.push_back(m->inputs[i].getVoltage()); for(auto&o:m->outputs)cap.push_back(o.getVoltage()); } }
  app::ModuleWidget* w=mo->createModuleWidget(m);
  // live: 秒。音を鳴らしながら画面も実時間で動かし、時間とともに育つ表示（Hive の稜線など）を撮れるようにする
  double live=json_number_value(json_object_get(s,"live"));
  if(!done&&live>0){ int64_t n=N; double t0=system::getTime(); while(system::getTime()-t0<live){ int64_t to=N+(int64_t)((system::getTime()-t0)*sr);
    for(;n<to;n++){ a.frame=n; for(auto&q:sigs){float y=q.second.next(n/sr,1/sr); for(int c=0;c<q.second.ch;c++)m->inputs[q.first].setVoltage(y,c);} m->process(a); }
    w->step(); system::sleep(0.02); } }
  if(!done){ done=true; std::string dir=env("SHOT_OUT","/tmp");
   if(wantCap){ std::ofstream f(dir+"/"+slug+".f32",std::ios::binary); f.write((char*)cap.data(),cap.size()*4); }
   json_t*r=json_object(); json_object_set_new(r,"model",json_string(mo->slug.c_str())); json_object_set_new(r,"sampleRate",json_real(sr)); json_object_set_new(r,"width",json_real(w->box.size.x)); json_object_set_new(r,"height",json_real(w->box.size.y));
   json_t*cols=json_array(); for(int i:capIn)json_array_append_new(cols,json_string(("in:"+(m->inputInfos[i]?m->inputInfos[i]->name:"")).c_str())); for(size_t i=0;i<m->outputs.size();i++)json_array_append_new(cols,json_string(("out:"+(m->outputInfos[i]?m->outputInfos[i]->name:"")).c_str())); json_object_set_new(r,"columns",cols);
   json_t*P=json_array(); for(auto*q:w->getParams()){ auto*pq=q->getParamQuantity(); json_t*j=pos(q,q->paramId,pq?pq->name:"",pq?pq->description:""); if(pq){ float cur=pq->getValue(); auto disp=[&](float x){pq->setImmediateValue(x);std::string z=pq->getDisplayValueString()+pq->getUnit();return z;};
     json_object_set_new(j,"min",json_real(pq->minValue));json_object_set_new(j,"max",json_real(pq->maxValue));json_object_set_new(j,"default",json_real(pq->defaultValue)); json_object_set_new(j,"dispMin",json_string(disp(pq->minValue).c_str()));json_object_set_new(j,"dispDefault",json_string(disp(pq->defaultValue).c_str()));json_object_set_new(j,"dispMid",json_string(disp((pq->minValue+pq->maxValue)/2).c_str()));json_object_set_new(j,"dispMax",json_string(disp(pq->maxValue).c_str())); pq->setImmediateValue(cur); json_object_set_new(j,"value",json_real(cur)); json_object_set_new(j,"display",json_string((pq->getDisplayValueString()+pq->getUnit()).c_str())); } json_array_append_new(P,j);} json_object_set_new(r,"params",P);
   json_t*I=json_array(); for(auto*q:w->getInputs()){ if(!q->isVisible())continue; auto*pp=q->getPortInfo(); json_array_append_new(I,pos(q,q->portId,pp?pp->name:"",pp?pp->description:""));} json_object_set_new(r,"inputs",I);
   json_t*O=json_array(); for(auto*q:w->getOutputs()){ if(!q->isVisible())continue; auto*pp=q->getPortInfo(); json_array_append_new(O,pos(q,q->portId,pp?pp->name:"",pp?pp->description:""));} json_object_set_new(r,"outputs",O);
   json_t*L=json_array(); findLights(w,math::Vec(),L); json_object_set_new(r,"lights",L);
   json_t*bp=json_array(); for(auto&b:m->bypassRoutes){json_array_append_new(bp,json_pack("[i,i]",b.inputId,b.outputId));} json_object_set_new(r,"bypass",bp);
   json_dump_file(r,(dir+"/"+slug+".json").c_str(),JSON_INDENT(1)); }
  return w; } };
void init(plugin::Plugin*p){ pi=p; json_error_t e; json_t*r=json_load_file(env("SHOT_SCENES","/dev/null").c_str(),0,&e); if(!r){WARN("scenes: %s",e.text);return;} size_t i; json_t*s; json_array_foreach(r,i,s){ auto*m=new SceneModel; m->s=s; m->slug=json_string_value(json_object_get(s,"id")); m->name=m->slug; p->addModel(m);} }
