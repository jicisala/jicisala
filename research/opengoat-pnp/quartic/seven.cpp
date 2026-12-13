// Local obstruction on seven red coordinates for any complementary quartic caps.
// No constraint on the total number of coordinates is used.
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
void require(bool b){if(!b)throw logic_error("consistency check failed");}
struct P{int r,f,odd,code;};
struct Row{int n=0; P p[12];};
P val[7][128];
Row opt[7][3],byr[7][3][171];
int wt[32],prd[32][5],slot[16];
vector<Word> perms;
void prep(){
 for(int k=0;k<=6;k++)for(int j=0;j<3;j++)
  for(int x=0;x<=k;x++)for(int y=0;y<=8;y++){
   if((y-x-4+2*(x%2?k-j:j))%6)continue;
   P z={((1<<x)-(1<<y))/3,1<<x,x&1,16*x+y};
   val[k][z.code]=z;
   auto &a=opt[k][j];require(a.n<12);a.p[a.n++]=z;
   require(abs(z.r)<=85);auto &b=byr[k][j][85+z.r];b.p[b.n++]=z;
  }
 int at=3;
 for(int i=0;i<32;i++){
   for(int j=0;j<5;j++)if(i>>j&1)prd[i][wt[i]++]=i^(1<<j);
   if(i&&i<16&&wt[i]<=2){slot[i]=at;at+=3;}
 }
 require(at==33&&opt[2][2].n==5);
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
struct Column{Word code;};
struct Table;
struct BaseJob{
 array<Cell,16> original;
 Word a;
 vector<Column> cols;
 Table* source[4]={};
 array<int,8> remap[4];
 vector<array<S,4>> projected;
 LL generated=0,tests=0,edges=0,tuples=0;
};
vector<BaseJob> jobs;
struct Generation{
 Cell v[32];
 BaseJob *q=nullptr;
 void base(){
   BaseJob b{};
   for(int i=0;i<16;i++)b.a[i]=v[i].code,b.original[i]=v[i];
   for(auto&p:perms)if(image(b.a,p)<b.a)return;
   jobs.push_back(move(b));
 }
 void column(){
   Column b;
   const auto &a=q->a;
   for(int h=1;h<16;h*=2)for(auto&p:perms){
      for(int j=0;j<16;j++){
        int t=p[j];if(t&h)t+=16-h;
        if(v[t].code<a[j])return;
        if(v[t].code>a[j])break;
      }
   }
   for(int i=0;i<16;i++)b.code[i]=v[16+i].code;
   q->cols.push_back(b);
 }
 void visit(int s,int end){
   if(s==end){if(end==16)base();else column();return;}
   int k=wt[s],j=0,F=0,R=0;
   for(int i=0;i<k;i++)j+=v[prd[s][i]].code>>4&1;
   if(s)for(int t=(s-1)&s;;t=(t-1)&s){
     F+=v[t].f;R+=v[t].r;if(!t)break;
   }
   if(k>=4&&(R<-85||R>85))return;
   const auto &row=k<4?opt[k][j%3]:byr[k][j%3][85+R];
   for(int i=0;i<row.n;i++){
     P z=row.p[i];
     if(k==1&&z.f!=2)continue;
     // Each pair in a competing face can be moved to mask 3.
     if(s>=16&&k==2&&z.code<q->a[3])continue;
     if(k>=5&&z.f!=F)continue;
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
// columns enumerate the bottom two levels of the two-coordinate slice.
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
     if(r<-85||r>85)return;
     u=&byr[2+k][j][85+r];if(!u->n)return;
   }
   if constexpr(i==7){
     int f=d[i].f+e[0].f-e[1].f-e[2].f-e[4].f+e[3].f+e[5].f+e[6].f;
     for(int l=0;l<u->n;l++)if(u->p[l].f==f){out->push_back(U(key));break;}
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
   Triple t;int n=cols.size();index.reserve(n*(n+1)/2+1);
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
// Check a joined word on the entire four-coordinate face. The two-coordinate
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
     if(r<-85||r>85)return false;
     row=&byr[2+k][j][85+r];
   }
   int l=0;
   if(k<3)l=(key>>slot[i])&7;
   else{
     int f=dF+(k==3?1:3)*e[0].f;
     for(int m=i;m;m&=m-1)f-=(k-2)*e[m&-m].f;
     for(int m=i;m;m=(m-1)&i)if(wt[m]==2)f+=e[m].f;
     while(l<row->n&&row->p[l].f!=f)++l;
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
 // The neighbor list contains only indices >= its own index. A loop
 // permits distinct additional coordinates with identical columns.
 void run(){
   for(int x=0;x<4;x++)d[x].expand(q,x);
   m01=d[0].mask&d[1].mask;m012=(d[0].mask|d[1].mask)&d[2].mask;
   int n=q.cols.size();
   adj.resize(n);
   // A permutation preserving the base acts on columns. For each
   // unordered pair move the higher orbit's member to its least index.
   map<Word,int> index;
   for(int i=0;i<n;i++)index.emplace(q.cols[i].code,i);
   require(index.size()==q.cols.size());
   vector<vector<int>> action;
   vector<int> first(n);iota(first.begin(),first.end(),0);
   for(auto &p:perms)if(image(q.a,p)==q.a){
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
   for(int i=0;i<n;i++)for(int j:adj[i])for(int k:adj[j]){
     if(!binary_search(adj[i].begin(),adj[i].end(),k))continue;
     q.tuples++;
   }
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
 int workers=argc>=2?stoi(argv[1]):1;
 require(workers>0);
 prep();Generation{}.visit(0,16);
 parallel(workers,jobs.size(),[](int i){Generation{}.fillColumns(jobs[i]);});
 LL nc=0,kept=0;
 for(auto&q:jobs){nc+=q.generated;kept+=q.cols.size();}
 cout<<"bases "<<jobs.size()<<" columns "<<nc<<endl;
 jobs.erase(remove_if(jobs.begin(),jobs.end(),[](const BaseJob &q){return q.cols.empty();}),jobs.end());
 cout<<"nonempty "<<jobs.size()<<" bases "<<kept<<" columns"<<endl;
 for(auto&q:jobs)registerBase(q);
 for(auto &[k,t]:tables)tasks.push_back(&t);
 sort(tasks.begin(),tasks.end(),[](auto x,auto y){return x->cols.size()>y->cols.size();});
 sort(jobs.begin(),jobs.end(),[](auto&x,auto&y){return x.cols.size()>y.cols.size();});
 parallel(workers,tasks.size(),[](int i){tasks[i]->build();});
 cout<<"triangle tables "<<tasks.size()<<endl;
 parallel(workers,jobs.size(),[](int i){Solver(jobs[i]).run();});
 LL tests=0,edges=0,tuples=0;
 for(auto&q:jobs){tests+=q.tests;edges+=q.edges;tuples+=q.tuples;}
 cout<<"pairs tested "<<tests<<" compatible including loops "<<edges<<endl;
 cout<<"three-column multisets "<<tuples<<endl;
 return tuples!=0;
}
