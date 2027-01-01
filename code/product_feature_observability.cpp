// Exhaustive fiber observability, all simple graphs on <=6 vertices.
#include <bits/stdc++.h>
using namespace std;
int main(){
  uint64_t graphs=0,fibers=0,bits=0,zeroPairs=0,forestPairs=0;
  int minGeneral=99,minForest=99;
  int firstGeneralN=-1,firstGeneralG=-1,firstForestN=-1,firstForestG=-1;
  for(int n=0;n<=6;n++){
    vector<pair<int,int>> es;
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)es.push_back({u,v});
    int X=1<<n,G=1<<es.size();
    vector<int> full(X);
    for(int x=0;x<X;x++)for(int j=0;j<(int)es.size();j++){
      auto [u,v]=es[j];if((x>>u&1)&&(x>>v&1))full[x]|=1<<j;
    }
    vector<int> adj(n);
    for(int g=0;g<G;g++){
      ++graphs;fill(adj.begin(),adj.end(),0);
      for(int j=0;j<(int)es.size();j++)if(g>>j&1){auto [u,v]=es[j];adj[u]|=1<<v;adj[v]|=1<<u;}
      // component sizes and acyclicity independently.
      vector<int> comp(n),isTree(n);int left=X-1;
      while(left){
        int C=left&-left,old=0;
        while(C!=old){old=C;for(int u=0;u<n;u++)if(C>>u&1)C|=adj[u];}
        left&=~C;int sz=__builtin_popcount((unsigned)C),deg=0;
        for(int u=0;u<n;u++)if(C>>u&1)deg+=__builtin_popcount((unsigned)adj[u]);
        for(int u=0;u<n;u++)if(C>>u&1){comp[u]=sz;isTree[u]=(deg==2*(sz-1));}
      }
      unordered_map<int,pair<int,int>> data;
      for(int x=0;x<X;x++){
        int z=full[x]&g;
        auto it=data.find(z);
        if(it==data.end())data.emplace(z,make_pair(x,x));
        else{it->second.first&=x;it->second.second|=x;}
      }
      for(auto [z,ab]:data){
        ++fibers;int U=0;
        for(int j=0;j<(int)es.size();j++)if(z>>j&1){auto [u,v]=es[j];U|=(1<<u)|(1<<v);}
        int dominate=U;
        for(int u=0;u<n;u++)if(U>>u&1)dominate|=adj[u];
        int fixed=(X-1)&~(ab.first^ab.second);
        assert(fixed==dominate&&ab.first==U);
        bits+=n;
        int zeros=fixed&~U;
        for(int j=0;j<(int)es.size();j++)if(g>>j&1){
          auto [u,v]=es[j];
          if((zeros>>u&1)&&(zeros>>v&1)){
            ++zeroPairs;assert(comp[u]>=4);
            if(comp[u]<minGeneral){minGeneral=comp[u];firstGeneralN=n;firstGeneralG=g;}
            if(isTree[u]){
              ++forestPairs;assert(comp[u]>=6);
              if(comp[u]<minForest){minForest=comp[u];firstForestN=n;firstForestG=g;}
            }
          }
        }
      }
    }
  }
  cout<<"graphs="<<graphs<<" fibers="<<fibers<<" bit_observability_checks="<<bits
      <<" adjacent_determined_zero_pairs="<<zeroPairs<<" forest_pairs="<<forestPairs<<"\n";
  cout<<"minimum_component_general="<<minGeneral<<" witness_n="<<firstGeneralN<<" graph_mask="<<firstGeneralG
      <<" minimum_component_forest="<<minForest<<" witness_n="<<firstForestN<<" graph_mask="<<firstForestG<<"\n";
}
