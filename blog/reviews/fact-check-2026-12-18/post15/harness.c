#include <stdio.h>
#include <stdlib.h>
#include "yaAGC/yaAGC.h"
#include "yaAGC/agc_engine.h"
static agc_t S;
static double frac(int w){ w&=077777; if(w&040000) return -((~w)&037777)/16384.0; return w/16384.0;}
int main(int argc,char**argv){
  if(agc_engine_init(&S,argv[1],NULL,0)){fprintf(stderr,"init fail\n");return 1;}
  int done=strtol(argv[2],0,8); int temk=0100, sq=0101;
  int lastZ=-1; long n=0;
  while(n++<200000){
    agc_engine(&S);
    int z=S.Erasable[0][RegZ]&07777;
    if(z!=lastZ && !S.PendFlag){
      int a=S.Erasable[0][RegA]&0177777, l=S.Erasable[0][RegL]&077777;
      printf("Z=%04o A=%06o (%.5f) L=%05o TEMK=%05o (%.5f) SQ=%05o (%.5f)\n",z,a,frac(a),l,
        S.Erasable[0][temk]&077777,frac(S.Erasable[0][temk]),S.Erasable[0][sq]&077777,frac(S.Erasable[0][sq]));
      lastZ=z;
      if(z==done) break;
    }
  }
  return 0;
}
