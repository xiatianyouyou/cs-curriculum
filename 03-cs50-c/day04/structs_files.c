#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
typedef struct { char name[16]; int valence; int arousal; } Emotion; // sync Xiaoyou affective computing
static void bump(Emotion *e,int d){ e->valence+=d; }
static int cmp_valence(const void*a,const void*b){ return ((const Emotion*)b)->valence-((const Emotion*)a)->valence; }
int main(void){
 int passed=0;
 Emotion joy={"joy",8,7}, calm={"calm",6,2};
 assert(joy.valence==8 && calm.arousal==2); passed++;
 Emotion *p=&joy; bump(p,1); assert(joy.valence==9); passed++; // -> through pointer
 Emotion copy=joy; copy.valence=0; assert(joy.valence==9 && copy.valence==0); passed++; // struct copy independent
 Emotion arr[]={{"sad",-7,3},{"joy",9,7},{"calm",6,2},{"anger",-8,9}};
 qsort(arr,4,sizeof(Emotion),cmp_valence);
 assert(strcmp(arr[0].name,"joy")==0 && strcmp(arr[3].name,"anger")==0); passed++;
 assert(sizeof(Emotion)>=16+4+4); passed++; // padding may add
 // heap array of structs
 Emotion *heap=malloc(2*sizeof(Emotion)); assert(heap!=NULL);
 heap[0]=joy; heap[1]=calm; assert(heap[1].valence==6); free(heap); heap=NULL; assert(heap==NULL); passed++;
 // text file IO round-trip
 const char *path="/tmp/youyou_emotions.txt";
 FILE *f=fopen(path,"w"); assert(f); fprintf(f,"%s %d %d\n%s %d %d\n","joy",9,7,"calm",6,2); fclose(f);
 f=fopen(path,"r"); assert(f); char n1[16]; int v,a; assert(fscanf(f,"%15s %d %d",n1,&v,&a)==3);
 assert(strcmp(n1,"joy")==0 && v==9 && a==7); passed++;
 assert(fscanf(f,"%15s %d %d",n1,&v,&a)==3 && strcmp(n1,"calm")==0); passed++;
 assert(fscanf(f,"%15s %d %d",n1,&v,&a)==EOF); fclose(f); passed++; // EOF check
 // binary fwrite/fread round-trip
 const char *bp="/tmp/youyou_emotions.bin";
 f=fopen(bp,"wb"); assert(f); assert(fwrite(arr,sizeof(Emotion),4,f)==4); fclose(f);
 Emotion back[4]; f=fopen(bp,"rb"); assert(f); assert(fread(back,sizeof(Emotion),4,f)==4); fclose(f);
 assert(strcmp(back[0].name,"joy")==0 && back[0].valence==9); passed++;
 assert(fopen("/tmp/does_not_exist_youyou_xyz","r")==NULL); passed++; // fopen failure is NULL, check before use
 // nested struct + array member access
 typedef struct { Emotion top; int count; } Report;
 Report r={joy,4}; assert(r.top.valence==9 && r.count==4); passed++;
 printf("structs_files: %d/12 passed\n",passed);
 assert(passed==12);
 return 0;
}
