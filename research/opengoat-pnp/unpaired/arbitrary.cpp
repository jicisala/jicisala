// Arbitrary (4,b) degree caps modulo 63. See arbitrary.md.
// Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
// Adapted from ../quartic/quartic.cpp, now in modular arithmetic.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <thread>
#include <utility>
#include <vector>
using namespace std;
using U=uint32_t;
using Packed=uint64_t;
using S=uint16_t;
using LL=long long;
using Word=array<unsigned char,16>;
using TKey=array<unsigned char,8>;
using Vec=array<int,26>;
void require(bool b){if(!b)throw logic_error("consistency check failed");}

struct P{int r,f,odd,code;};
struct Row{int n=0; P p[12];};
P val[7][128];
Row opt[7][3],byr[7][3][21];
int wt[32],prd[32][5],slot[16];
vector<Word> perms;
string branch;

void prep(){
 for(int k=0;k<=6;k++)for(int j=0;j<3;j++)
  for(int x=0;x<=min(k,5);x++)for(int y=0;y<=5;y++){
   if((y-x-4+2*(x%2?k-j:j))%6)continue;
   P z={((1<<x)-(1<<y))/3,1<<x,x&1,16*x+y};
   val[k][z.code]=z;
   auto &a=opt[k][j];require(a.n<12);a.p[a.n++]=z;
   require(abs(z.r)<=10);auto &b=byr[k][j][(z.r+210)%21];b.p[b.n++]=z;
  }
 int at=3;
 for(int i=0;i<32;i++){
   for(int j=0;j<5;j++)if(i>>j&1)prd[i][wt[i]++]=i^(1<<j);
   if(i&&i<16&&wt[i]<=2){slot[i]=at;at+=3;}
 }
 require(at==33&&opt[2][0].n==3);
 for(int j=0;j<3;j++){
   require(opt[3][j].n<=6);
   for(auto&r:byr[4][j])require(r.n<=5);
 }
 int p[]={1,2,4,8};
 do{
  Word w{};
  for(int s=0;s<16;s++)for(int i=0;i<4;i++)if(s>>i&1)w[s]|=p[i];
  perms.push_back(w);
 }while(next_permutation(p,p+4));
}
Word image(const Word&x,const Word&p){
 Word y;for(int i=0;i<16;i++)y[i]=x[p[i]];return y;
}
struct Cell{int code,r,f;}; // r and f are multilinear coefficients
struct Column{Word code;Vec v;};
struct Table;
struct BaseJob{
 array<Cell,16> original;
 Word a;
 vector<Column> cols;
 Vec low;
 Table* source[4]={};
 array<int,8> remap[4];
 vector<array<S,4>> projected;
 LL generated=0,tests=0,edges=0,remaining=0;
 string output;
};
vector<BaseJob> jobs;
int reds;

// Compare only bases obtained by replacing a blue point.
Word canonical(Word w) {
  Word answer=w;
  for(auto &p:perms)if(p[1]==1)answer=min(answer,image(w,p));
  return answer;
}
map<Word,int> sizes;
void preferBase(BaseJob &q){

  auto &v=q.cols;
  const auto &keys=sizes;
  auto first=make_pair(keys.at(q.a),q.a);
  v.erase(remove_if(v.begin(),v.end(),[&](const Column&c){
    if(branch=="even"&&(c.code[1]&16))return false;
    for(int bit:{2,4,8}){
      Word b;
      for(int i=0;i<16;i++)b[i]=(i&bit)?c.code[i^bit]:q.a[i];
      b=canonical(b);
      auto ptr=keys.find(b);
      if(ptr==keys.end()||make_pair(ptr->second,b)<first)return true;
    }
    return false;
  }),v.end());

}
struct Generation{
 Cell v[32];
 BaseJob *q=nullptr;
 void base(){
   BaseJob b{};
   for(int i=0;i<16;i++)b.a[i]=v[i].code,b.original[i]=v[i];
   for(auto&p:perms)if((reds==4||p[1]==1)&&image(b.a,p)<b.a)return;
   int j=0;
   for(int e:{3,5,6,9,10,12}){
     int r=-2*v[e].r;
     for(int t:{7,11,13,14})if((t&e)==e)r-=v[t].r;
     b.low[j++]=r;
   }
   for(int t:{7,11,13,14})b.low[j++]=3*v[t].r-2*v[t].f-v[15].f;

   for(int s=0;s<16;s++){
     int r=4;
     for(int i:{1,2,4,8})r-=((b.a[s]^b.a[s^i])&16)!=0;
     b.low[s+10]=r%3;
   }
   jobs.push_back(move(b));
 }
 void column(){
   Column b;
   int j=0;
   for(int e:{3,5,6,9,10,12})b.v[j++]=v[16+e].r;
   for(int t:{7,11,13,14})b.v[j++]=v[16+t].f;
   for(int i=0;i<16;i++){
     b.code[i]=v[16+i].code;
     b.v[10+i]=((b.code[i]^v[i].code)&16)!=0;
   }
   q->cols.push_back(b);
 }
 void visit(int s,int end){
   if(s==end){if(end==16)base();else column();return;}
   int k=wt[s],j=0,F=0,R=0;
   for(int i=0;i<k;i++)j+=v[prd[s][i]].code>>4&1;
   if(s)for(int t=(s-1)&s;;t=(t-1)&s){
     F+=v[t].f;R+=v[t].r;if(!t)break;
   }

   const auto &row=k<4?opt[k][j%3]:byr[k][j%3][(R+2100)%21];
   for(int i=0;i<row.n;i++){
     P z=row.p[i];
     if(k==1&&z.f!=(s<(1<<reds)?2:1))continue;
     if(k==2 && (s&1)){
       if(branch=="good"&&z.f!=2)continue;
       if(branch=="even"&&s<16&&z.odd)continue;
     }
     if(k>=5&&(z.f-F)%63)continue;
     v[s]={z.code,z.r-R,z.f-F};
     visit(s+1,end);
   }
 }
 void fillColumns(BaseJob&b){
   q=&b;copy(b.original.begin(),b.original.end(),v);
   visit(16,32);b.generated=b.cols.size();

   b.cols.shrink_to_fit();
 }
};

// Project onto three base coordinates. For a fixed pair of projected
// columns enumerate the bottom two levels of the two-blue slice.
// Pack each of the seven row indices into three bits. A two-base index
// refers to the row at its forced R.
struct Triple{
 P d[8],e[8];vector<U> *out;
 template<int i>void rec(int key){
   constexpr int k=i==0?0:i==7?3:i==3||i==5||i==6?2:1;
   int j=d[i].odd;for(int l=0;l<k;l++)j+=e[prd[i][l]].odd;
   j%=3;
   const Row*u;
   if constexpr(k<2)u=&opt[2+k][j];
   else{
     int r=d[i].r-(k-1)*e[0].r;
     for(int m=i;m;m&=m-1)r+=e[m&-m].r;

     u=&byr[2+k][j][(r+2100)%21];if(!u->n)return;
   }
   if constexpr(i==7){
     int f=d[i].f+e[0].f-e[1].f-e[2].f-e[4].f+e[3].f+e[5].f+e[6].f;
     for(int l=0;l<u->n;l++)if((u->p[l].f-f)%63==0){out->push_back(U(key));break;}
   }else{

     for(int l=0;l<u->n;l++){
       auto v=u->p[l];
       e[i]={v.r-d[i].r,v.f-d[i].f,v.odd,0};
       rec<i+1>(key+(l<<(3*i)));
     }
   }
 }
 void gen(const TKey&a,const TKey&b,const TKey&c,vector<U>&v){
  for(int i=0;i<8;i++){
   auto x=val[wt[i]][a[i]],y=val[1+wt[i]][b[i]],z=val[1+wt[i]][c[i]];
   d[i]={y.r+z.r-x.r,y.f+z.f-x.f,y.odd+z.odd,0};
  }
  out=&v;rec<0>(0);
 }
};
struct Table{
 TKey a;
 vector<TKey> cols;
 map<TKey,int> ids;
 vector<U> index;vector<U> words;
 vector<vector<S>> groups;
 int add(TKey c){
   auto [x,fresh]=ids.emplace(c,(int)cols.size());if(fresh)cols.push_back(c);return x->second;
 }
 void build(){
   Triple t;int n=cols.size();require(n<10001);index.reserve(n*(n+1)/2+1);
   // A table is shared by all occurrences of a given three-subset.
   // A projected pair is queried only when the projections belong
   // to columns of the same base and the same restriction.
   vector<vector<uint64_t>> needed(n,vector<uint64_t>((n+63)/64));
   for(auto &g:groups){
     vector<uint64_t> mask((n+63)/64);
     for(int j:g)mask[j/64]|=uint64_t(1)<<(j%64);
     for(int i:g)for(int k=0;k<=i/64;k++)needed[i][k]|=mask[k];
   }
   for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
      require(words.size()<UINT32_MAX);index.push_back(U(words.size()));
      if(needed[i][j/64]>>(j%64)&1)t.gen(a,cols[i],cols[j],words);
   }
   require(words.size()<UINT32_MAX);index.push_back(U(words.size()));
 }
};
map<TKey,Table> tables;
vector<Table*> tasks;
void registerBase(BaseJob &job){
 job.projected.resize(job.cols.size());
 for(int x=0;x<4;x++){
   TKey a;a.fill(255);
   int p[3]={},n=0;
   for(int i=0;i<4;i++)if(x!=i)p[n++]=1<<i;
   do{
     array<int,8> masks={};TKey b;
     for(int i=0;i<8;i++){
       for(int j=0;j<3;j++)if(i>>j&1)masks[i]|=p[j];
       b[i]=job.a[masks[i]];
     }
     if(b<a)a=b,job.remap[x]=masks;
   }while(next_permutation(p,p+3));
   auto &t=tables[a];t.a=a;job.source[x]=&t;
   vector<S> group;
   for(int j=0;j<job.cols.size();j++){
     TKey b;
     for(int i=0;i<8;i++)b[i]=job.cols[j].code[job.remap[x][i]];
     int id=t.add(b);require(id<10000);job.projected[j][x]=S(id);group.push_back(S(id));
   }
   sort(group.begin(),group.end());group.erase(unique(group.begin(),group.end()),group.end());
   t.groups.push_back(move(group));
 }
}
// Translate a projected word into global base labels.
struct Entry{U start,stop;};
struct View{
 vector<Packed> words;
 vector<Entry> entries;
 vector<int> offsets;
 int n;
 Packed mask;
 void expand(const BaseJob &q,int x){
   mask=7;
   int shift[7]={};
   for(int i=1;i<=6;i++){
     shift[i]=slot[q.remap[x][i]];
     mask|=Packed(7)<<shift[i];
   }
   auto &t=*q.source[x];
   vector<int> vi(t.cols.size(),-1),sub;
   for(auto p:q.projected)if(vi[p[x]]<0)vi[p[x]]=0;
   for(int i=0;i<vi.size();i++)if(vi[i]>=0)vi[i]=sub.size(),sub.push_back(i);
   n=sub.size();entries.resize(n*n);words.reserve(n*n*3);
   for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
      int k=sub[i]*(sub[i]+1)/2+sub[j];
      U lo=U(words.size());for(U u=t.index[k];u<t.index[k+1];u++){
        U local=t.words[u];Packed w=local&7;
        for(int j=1;j<=6;j++)w|=Packed((local>>(3*j))&7)<<shift[j];
        words.push_back(w);
      }
      require(words.size()<UINT32_MAX);entries[i*n+j]=entries[j*n+i]=Entry{lo,U(words.size())};
   }
   offsets.resize(q.cols.size());
   for(int i=0;i<q.cols.size();i++)offsets[i]=vi[q.projected[i][x]];
 }
};

// Check a joined word on the entire four-coordinate face. The two-blue
// difference has caps one for R and two for F.
bool check(const Word &a,const Word &b,const Word &c,Packed key){
 P e[16];
 for(int i=0;i<16;i++){
   int k=wt[i];
   P z=val[k][a[i]],x=val[1+k][b[i]],y=val[1+k][c[i]];
   int dR=x.r+y.r-z.r,dF=x.f+y.f-z.f;
   int j=x.odd+y.odd;
   for(int m=0;m<k;m++)j+=e[prd[i][m]].odd;
   j%=3;
   const Row *row;
   if(k<2)row=&opt[2+k][j];
   else{
     int r=dR-(k-1)*e[0].r;
     for(int m=i;m;m&=m-1)r+=e[m&-m].r;

     row=&byr[2+k][j][(r+2100)%21];
   }
   int l=0;
   if(k<3)l=(key>>slot[i])&7;
   else{
     int f=dF+(k==3?1:3)*e[0].f;
     for(int m=i;m;m&=m-1)f-=(k-2)*e[m&-m].f;
     for(int m=i;m;m=(m-1)&i)if(wt[m]==2)f+=e[m].f;
     while(l<row->n&&(row->p[l].f-f)%63)++l;
   }
   if(l>=row->n)return false;
   auto v=row->p[l];
   e[i]={v.r-dR,v.f-dF,v.odd,0};
 }
 return true;
}
struct Solver{
 View d[4];
 Packed m01,m012;
 vector<vector<int>> adj;
 BaseJob &q;
 explicit Solver(BaseJob &b):q(b){}
 bool pairOK(int i,int j,const Entry **r){
   Entry a=r[0][d[0].offsets[j]],b=r[1][d[1].offsets[j]];
   if(a.start==a.stop||b.start==b.stop)return false;
   Entry c=r[2][d[2].offsets[j]],f=r[3][d[3].offsets[j]];
   if(c.start==c.stop||f.start==f.stop)return false;
   for(U v=a.start;v<a.stop;v++){
     Packed av=d[0].words[v];
     for(U w=b.start;w<b.stop;w++){
       Packed bv=d[1].words[w];
       if((av^bv)&m01)continue;
       Packed ab=av|bv;
       for(U y=c.start;y<c.stop;y++){
         Packed cv=d[2].words[y];
         if((ab^cv)&m012)continue;
         Packed abc=ab|cv;
         for(U z=f.start;z<f.stop;z++)
           if((abc&d[3].mask)==d[3].words[z] &&
              check(q.a,q.cols[i].code,q.cols[j].code,abc))return true;
       }
     }
   }
   return false;
 }
// Sum of other columns is confined to an interval in each entry.
// A repeated contribution can cover the whole residue range.
void prune(){
 int n=int(q.cols.size());
 vector<vector<int>> nbr(n);
 vector<int> alive(n,1),loop(n);
 for(int i=0;i<n;i++)for(int j:adj[i]){
   nbr[i].push_back(j);
   if(i==j)loop[i]=1;
   else nbr[j].push_back(i);
 }
 bool change;
 do {
   change=false;
   for(int i=0;i<n;i++)if(alive[i]){
     array<LL,26> lo{},hi{};
     for(int j:nbr[i])if(alive[j]){
       for(int d=0;d<26;d++){
         int x=q.cols[j].v[d];
         if(x<0)lo[d]+=loop[j]?-100000:x;
         if(x>0)hi[d]+=loop[j]? 100000:x;
       }
     }
     bool fail=false;
     for(int d=0;d<26;d++){
       int mod=d<6?21:d<10?63:3;
       int t=q.low[d]-q.cols[i].v[d];
       if(((t-lo[d])%mod+mod)%mod>hi[d]-lo[d])fail=true;
     }
     if(fail){alive[i]=0;change=true;}
   }
 }while(change);
 auto code=[](const Word& a){
   string u;for(int i:a)u+=char('0'+(i>>4));return u;
 };
 for(int i=0;i<n;i++)if(alive[i]){
   q.remaining++;
   q.output+="v "+code(q.a)+" "+code(q.cols[i].code)+" "+to_string(loop[i])+"\n";
   for(int j:adj[i])if(alive[j]&&i!=j)
     q.output+="e "+code(q.a)+" "+code(q.cols[i].code)+" "+code(q.cols[j].code)+"\n";
 }
}
 void run(){
   for(int x=0;x<4;x++)d[x].expand(q,x);
   m01=d[0].mask&d[1].mask;m012=(d[0].mask|d[1].mask)&d[2].mask;
   int n=q.cols.size();
   require(n<50000);adj.resize(n);
   // A permutation preserving the base acts on columns. For each
   // unordered pair move the higher orbit's member to its least index.
   map<Word,int> index;
   for(int i=0;i<n;i++)index.emplace(q.cols[i].code,i);
   require(index.size()==q.cols.size());
   vector<vector<int>> action;
   vector<int> first(n);iota(first.begin(),first.end(),0);
   for(auto &p:perms)if((reds==4||p[1]==1)&&image(q.a,p)==q.a){
     vector<int> row(n);
     for(int i=0;i<n;i++){
       row[i]=index.at(image(q.cols[i].code,p));
       first[i]=min(first[i],row[i]);
     }
     action.push_back(move(row));
   }
   for(int i=0;i<n;i++)if(first[i]==i){
     const Entry *r[4];
     for(int x=0;x<4;x++)r[x]=&d[x].entries[d[x].n*d[x].offsets[i]];
     for(int j=0;j<n;j++)if(first[j]<=i){
       ++q.tests;
       if(!pairOK(i,j,r))continue;
       for(auto &p:action){
         auto [a,b]=minmax(p[i],p[j]);adj[a].push_back(b);
       }
     }
   }

   for(int i=0;i<n;i++){
     auto &v=adj[i];sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());
     q.edges+=v.size();

   }
   prune();

 }
};
template<class F>void parallel(int n,int count,F f){
 atomic<int> next{0};vector<thread> threads;
 for(int i=0;i<n;i++)threads.emplace_back([&]{
   for(;;){int k=next++;if(k>=count)break;f(k);}
 });
 for(auto&t:threads)t.join();
}
int main(int argc,char**argv){
 require(argc>=2&&argc<=3);

 branch=argv[1];
 require(branch=="good"||branch=="even"||branch=="four");
 reds=branch=="four"?4:1;
 int workers=argc>=3?stoi(argv[2]):1;
 cout<<"case "<<branch<<endl;
 require(workers>0);
 prep();Generation{}.visit(0,16);
 parallel(workers,jobs.size(),[](int i){Generation{}.fillColumns(jobs[i]);});
 LL nc=0,kept=0;
 for(auto&q:jobs){nc+=q.generated;kept+=q.cols.size();}
 cout<<"bases "<<jobs.size()<<" columns "<<nc<<endl;
 jobs.erase(remove_if(jobs.begin(),jobs.end(),[](const BaseJob &q){return q.cols.empty();}),jobs.end());
 cout<<"nonempty "<<jobs.size()<<" bases "<<kept<<" columns"<<endl;
 if(reds==1){
   for(auto&q:jobs)sizes[q.a]=int(q.cols.size());
   if(branch=="good")for(auto &item:sizes){
     bool normal=true;
     for(int i=0;i<16;i++)if((item.first[i]>>4)!=(i&1))normal=false;
     if(normal)item.second=999999999;
   }
   parallel(workers,jobs.size(),[](int i){preferBase(jobs[i]);});
   jobs.erase(remove_if(jobs.begin(),jobs.end(),[](const BaseJob&q){return q.cols.empty();}),jobs.end());
   LL count=0;for(auto&q:jobs)count+=q.cols.size();
   cout<<"after replacement "<<jobs.size()<<" bases "<<count<<" columns"<<endl;
 }
 for(auto&q:jobs)registerBase(q);
 for(auto &[k,t]:tables)tasks.push_back(&t);
 sort(tasks.begin(),tasks.end(),[](auto x,auto y){return x->cols.size()>y->cols.size();});
 sort(jobs.begin(),jobs.end(),[](auto&x,auto&y){return x.cols.size()!=y.cols.size()?x.cols.size()>y.cols.size():x.a<y.a;});
 parallel(workers,tasks.size(),[](int i){tasks[i]->build();});
 cout<<"triangle tables "<<tasks.size()<<endl;
 parallel(workers,jobs.size(),[](int i){Solver(jobs[i]).run();});
 LL tests=0,edges=0,remaining=0;
 int active=0;
 for(auto&q:jobs){
   tests+=q.tests;edges+=q.edges;remaining+=q.remaining;
   if(q.remaining){active++;cout<<q.output;}
 }
 cout<<"pairs tested "<<tests<<" compatible including loops "<<edges<<endl;
 cout<<"live bases "<<active<<" live columns "<<remaining<<endl;
 if(branch=="even")require(active==0);
 if(branch=="good")require(active==1 && remaining==1);
 if(branch=="four")require(active==12 && remaining==187);
 return cout.good()?0:2;
}
