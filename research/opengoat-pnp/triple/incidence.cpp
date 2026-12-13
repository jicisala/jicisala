// Test small exceptional supports when the red count differs from five.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
static int res(int x){return (x%3+3)%3;}
struct Vertex {int sign,mask;};
constexpr int D=10;
struct Search{
 int d,u,m,q,c;
 int W[1<<D]{};
 int capacity[D]{},prod[D]{};
 Vertex chosen[5*D+4]{};
 vector<Vertex> options[D];
 uint64_t visited=0,complete=0,special=0;
 bool together;
 int pairval(Vertex x,Vertex y)const{
    return res(c*(W[x.mask&y.mask]+q*x.sign*y.sign));
 }
 // Test the necessary margins through sets of size at most four.
 bool test(int h,Vertex v)const{
    for(int j=0;j<h;++j){
        auto a=chosen[j];
        int mix=res(W[a.mask&v.mask]+q*a.sign*v.sign);
        if(mix && mix!=res(c*a.sign*v.sign))return false;
        if(c || m%3==0)for(int i=0;i<j;++i){
            auto b=chosen[i];
            int t=res(m*W[a.mask&b.mask&v.mask]+pairval(a,v)+pairval(b,v)+pairval(a,b));
            if(!(m%3))t=W[a.mask&b.mask&v.mask];
            if(t && t!=res(a.sign*b.sign*v.sign))return false;
            for(int k=0;k<i;k++){
                auto z=chosen[k];
                int g=z.mask&v.mask,h=a.mask&b.mask;
                int s3=W[g&a.mask]+W[g&b.mask]+W[h&z.mask]+W[h&v.mask];
                if(m%3==0){
                    if(res(W[g&h]+s3))return false;
                }else{
                    int es=pairval(a,b)+pairval(a,z)+pairval(a,v)+pairval(b,z)+pairval(b,v)+pairval(z,v);
                    int t4=res(m*W[g&h]+s3-m*es);
                    if(t4 && t4!=res(a.sign*b.sign*z.sign*v.sign))return false;
                }
            }
        }
    }
    return true;
 }
 // Append at most three representatives of each unused color for testing.
 bool finish(int h,int red){
    for(int i=0;i<d;++i)if(prod[i]!=(i<u?1:-1))return false;
    for(int i=1;i<d;++i)if(i!=u){
        int j=0;
        while(j<h && (((chosen[j].mask>>i)^(chosen[j].mask>>(i-1)))&1)==0)++j;
        if(j==h)return false;
    }
    ++complete;
    for(int n=10+m;n<=5*d+18;n+=9)
      for(int p=(5+3*q)%9;p<=n;p+=9){
        if(p==5 || p<red || n-p<h-red)continue;
        if(together && n!=h)continue;
        int a=p-red,b=n-p-h+red;
        if(a && (!q || res(q*(1+m))))continue;
        if(b && ((!q && !(m%3)) || res(q*(1-m))))continue;
        if(!q && b>(m%3==1?1:5))continue;
        int idx=h;
        bool ok=true;
        for(int sign:{1,-1}){
            int count=sign==1?b:a;
            for(int k=0;k<min(3,count);++k){
                Vertex v{sign,0};
                if(!test(idx,v)){ok=false;break;}
                chosen[idx++]=v;
            }
            if(!ok)break;
        }
        if(ok){
            if(d==10 && u==0 && m==4 && q==1 && red==8 && h==8 && p==8){
                int core=0;
                for(int i=0;i<8;++i)core+=chosen[i].mask==1023;
                if(core==3){++special;return false;}
            }
            if(d==10 && u==10 && m==7 && q==2 && red==2 && h==7 && p==2){
                int core=0;
                for(int i=0;i<7;++i)core+=chosen[i].mask==1023 && chosen[i].sign<0;
                if(core==2){++special;return false;}
            }
            cout<<"survivor "<<d<<" "<<u<<" "<<m<<" "<<q<<" "<<n<<" "<<p;
            for(int k=0;k<h;++k)cout<<" "<<chosen[k].sign*chosen[k].mask;
            cout<<endl;return true;
        }
    }
    return false;
 }
 // tied marks each column still indistinguishable from the preceding one.
 bool go(int h,int red,int start,int tied){
    ++visited;
    int i=0;
    while(i<d && !capacity[i])++i;
    if(i==d)return finish(h,red);
    int filled=0,left=0;
    for(int j=i;j<d;++j){
        if(!capacity[j])filled |= 1<<j;
        left+=capacity[j];
    }
    int need=together?3:(q?1:2);
    int upper=h+left/need;
    if((!q && upper<14) || ((together || m%3==0) && upper<10+m))return false;
    for(int j=start;j<(int)options[i].size();++j){
        auto v=options[i][j];
        int z=v.mask;
        if((z&filled) || (z&tied&~(z<<1)))continue;
        bool ok=true;
        for(int a=i;a<d;++a)if((z>>a&1) && capacity[a]==1 && prod[a]*v.sign!=(a<u?1:-1)){ok=false;break;}
        if(!ok || !test(h,v))continue;
        for(int a=i;a<d;++a)if(z>>a&1){--capacity[a];prod[a]*=v.sign;}
        chosen[h]=v;
        if(go(h+1,red+(v.sign<0),capacity[i]?j:0,tied&~(z^(z<<1))))return true;
        for(int a=i;a<d;++a)if(z>>a&1){++capacity[a];prod[a]*=v.sign;}
    }
    return false;
 }
 // m stands for (b-5) mod 9 and q for (number of reds - 5)/3 mod 3.
 bool run(int d0,int u0,int m0,int q0){
    d=d0;u=u0;m=m0;q=q0;c=m/3;
    together=q && q!=c;
    if(res(2*u-d+q*(m*(m-1)/2-5)))return false;
    for(int j=0;j<d;++j){capacity[j]=5;prod[j]=1;options[j].clear();}
    for(unsigned z=1;z<(1u<<d);++z){
        W[z]=res(2*popcount(z&((1u<<u)-1))-popcount(z));
        if(together && popcount(z)<3)continue;
        for(int s:{1,-1})if(W[z]==res(q*(1-m*s)))options[countr_zero(z)].push_back({s,int(z)});
    }
    return go(0,0,0,((1<<d)-2)&~(1<<u));
 }
};
int main(){
 for(int d=1;d<=D;d++){
    Search t;
    for(int q:{1,2,0})for(int m=0;m<9;m++)for(int u=0;u<=d;u++){
        if(!q && m<3)continue;
        if(t.run(d,u,m,q))return 1;
    }
    cout<<d<<" "<<t.visited<<" "<<t.complete<<' '<<t.special<<endl;
 }
}
