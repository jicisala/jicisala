// Pairwise consistency of single-red faces, for b=11. No external libraries.
#include <algorithm>
#include <cstdio>
#include <utility>
using namespace std;
constexpr int n=11;
// Masks of possible mod-7 values of D_i(T), by activity of T and number of marked pairs mod 3.
constexpr int sets[2][3]={{1,6,72},{72,1,6}};
int table[3][3][7];

// One graph is empty. Enumerate the residues of the weighted degrees of the other.
namespace Empty {
int E[n][n],D[n],W,k,row[n];
long long leaves=0,seqs=0,nodes=0;
bool nextedge(int i,int j){
 ++nodes;
 if(i==n-1){
    ++leaves;
    return k && k%3==0;
 }
 if(j==n)return nextedge(i+1,i+2);
 bool tied=j>i+1 && D[j]==D[j-1];
 if(tied)for(int l=0;l<i;l++)if(E[l][j]!=E[l][j-1]){tied=false;break;}
 for(int z:{0,1,4}){
    if(k>=18 && z)continue;
    if(tied && z<E[i][j-1])continue;
    if(j==n-1 && ((row[i]+z)%7!=D[i] || (i==n-2 && (row[j]+z)%7!=D[j])))continue;
    bool ok=true;
    for(int l=0;l<i;l++){
        int t=((z!=0)+(E[l][i]!=0)+(E[l][j]!=0))%3;
        int outside=(W-D[l]-D[i]-D[j]+z+E[l][i]+E[l][j]+21)%7;
        if(!table[0][t][outside]){ok=false;break;}
    }
    if(!ok)continue;
    E[i][j]=E[j][i]=z;
    row[i]+=z; row[j]+=z; k+=(z>0);
    if(nextedge(i,j+1))return true;
    row[i]-=z; row[j]-=z; k-=(z>0);
 }
 return false;
}
bool seq(int i,int z){
 if(i==n){
    ++seqs;
    W=z*4%7;
    return nextedge(0,1);
 }
 for(int h=i?D[i-1]:0;h<7;h++){
    D[i]=h;
    if(seq(i+1,z+h))return true;
 }
 return false;
}
}

// Two small graphs. Number new vertices in order of first appearance.
namespace Sparse {
int A[n][n],B[n][n],d[n],W,ia,ib,target;
long long cnt,same,different;
bool feasible(int stop){
 for(int x=0;x<stop;x++)for(int y=x+1;y<stop;y++)for(int z=y+1;z<stop;z++){
    int i=((A[x][y]!=0)+(A[y][z]!=0)+(A[x][z]!=0))%3;
    int j=((B[x][y]!=0)+(B[y][z]!=0)+(B[x][z]!=0))%3;
    int u=(target-d[x]-d[y]-d[z]+B[x][y]+B[y][z]+B[x][z]-A[x][y]-A[y][z]-A[x][z]+140)%7;
    if(!table[i][j][u])return false;
 }
 return true;
}
void solve(int left,int M[n][n],int top,int start,int sg){
 if(!left){
    if(sg==-1)return solve(ib,B,top,0,1);
    if(W!=target)return;
    ++cnt;
    if(feasible(n)){
        bool diff=false;
        for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)
            if((A[x][y]!=0)!=(B[x][y]!=0))diff=true;
        if(diff)++different; else ++same;
    }
    return;
 }
 if(sg==1 && (W+left>target || W+4*left<target))return;
 for(int x=start/n;x<=top && x<n-1;x++){
    // Once the smaller endpoint is x all rows with index < x are final.
    if(sg==1 && x>=3 && !feasible(x))break;
    int lo=max(x+1,(x==start/n)? start%n : x+1);
    for(int y=lo;y<=max(top,x+1) && y<n;y++)for(int w:{1,4}){
        M[x][y]=w;
        d[x]+=sg*w; d[y]+=sg*w; W+=sg*w;
        solve(left-1,M,max(top,y+1),x*n+y+1,sg);
        M[x][y]=0;
        d[x]-=sg*w; d[y]-=sg*w; W-=sg*w;
    }
 }
}
bool check(int x,int y){
 ia=x;ib=y;cnt=same=different=0;
 for(target=ib-4*ia;target<=4*ib-ia;target+=3)solve(ia,A,0,0,-1);
 printf("%d %d %lld %lld %lld\n",ia,ib,cnt,same,different);
 fflush(stdout);
 return different==0;
}
}

int main(){
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int l=0;l<2;l++)
    for(int a=0;a<7;a++)for(int b=0;b<7;b++)
        if((sets[l][i]>>a&1)&&(sets[l][j]>>b&1))table[i][j][(a-b+7)%7]=1;
 if(Empty::seq(0,0))return 1;
 printf("degree lists, calls, leaves: %lld %lld %lld\n",Empty::seqs,Empty::nodes,Empty::leaves);
 fflush(stdout);
 for(auto [x,y]:{pair{1,1},pair{1,4},pair{1,7},pair{2,2},pair{2,5},pair{3,3},pair{1,10},pair{2,8}})
    if(!Sparse::check(x,y))return 1;
}
