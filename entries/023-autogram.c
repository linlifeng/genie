/* Autogram search used in entry 023. Build: gcc -O2 -o ag 023-autogram.c
   Run: ./ag "PREFIX" ITERATIONS SEED   (prints FOUND and the 26 counts, or the best error)
   Sentence form: PREFIX, then "N a's, ..., N y's and N z's." with "one b" singular; only letters counted. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static const char*ones[]={"zero","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen"};
static const char*tens[]={"","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"};
int W[100][26];
void addw(int*v,const char*s){for(;*s;s++) if(*s>='a'&&*s<='z') v[*s-'a']++; else if(*s>='A'&&*s<='Z') v[*s-'A']++;}
int main(int argc,char**argv){
  const char*prefix=argv[1]; long iters=atol(argv[2]); unsigned seed=argc>3?atoi(argv[3]):time(0); srand(seed);
  for(int n=0;n<100;n++){memset(W[n],0,sizeof W[n]); if(n<20) addw(W[n],ones[n]); else {addw(W[n],tens[n/10]); if(n%10) addw(W[n],ones[n%10]);}}
  int base[26]={0}; addw(base,prefix); addw(base,"and");
  for(int i=0;i<26;i++) base[i]++; /* the letter itself */
  int c[26],f[26],best=999; long restarts=0;
  for(int i=0;i<26;i++) c[i]=1+rand()%10;
  for(long t=0;t<iters;t++){
    memcpy(f,base,sizeof f);
    for(int i=0;i<26;i++){ int n=c[i]; if(n>99){n=99;} for(int j=0;j<26;j++) f[j]+=W[n][j]; if(c[i]>1) f[18]++; }
    int err=0; for(int i=0;i<26;i++) err+=abs(f[i]-c[i]);
    if(err==0){ printf("FOUND seed %u t %ld\n",seed,t); for(int i=0;i<26;i++) printf("%c=%d ",'a'+i,c[i]); printf("\n"); return 0;}
    if(err<best){best=err;}
    /* partial Robinson update: each letter moves to its true value with prob 1/2 */
    int changed=0;
    for(int i=0;i<26;i++) if(f[i]!=c[i] && (rand()&1)){ c[i]=f[i]; changed=1; }
    if(!changed){ int i=rand()%26; c[i]=f[i]; }
    if((t%200000)==199999 && err>0){ for(int i=0;i<26;i++) if(rand()%4==0) c[i]=1+rand()%40; restarts++; }
  }
  printf("none; best err %d restarts %ld\n",best,restarts); return 1;
}
