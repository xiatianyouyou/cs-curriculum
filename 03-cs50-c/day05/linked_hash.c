#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
typedef struct Node{int val; struct Node*next;} Node;
Node* push_front(Node*h,int v){Node*n=malloc(sizeof(Node)); if(!n) return h; n->val=v;n->next=h;return n;}
int contains(Node*h,int v){for(;h;h=h->next) if(h->val==v) return 1; return 0;}
int length(Node*h){int c=0;for(;h;h=h->next)c++;return c;}
Node* remove_val(Node*h,int v){if(!h)return NULL; if(h->val==v){Node*n=h->next;free(h);return n;} h->next=remove_val(h->next,v);return h;}
void free_list(Node*h){while(h){Node*n=h->next;free(h);h=n;}}
#define BUCKETS 8
unsigned hash_str(const char*s){unsigned h=5381; while(*s) h=h*33+(unsigned char)*s++; return h%BUCKETS;}
int main(void){
 Node*h=NULL; h=push_front(h,30); h=push_front(h,20); h=push_front(h,10);
 assert(h->val==10); assert(h->next->val==20); assert(length(h)==3);
 assert(contains(h,20)); assert(!contains(h,99));
 h=remove_val(h,20); assert(length(h)==2); assert(!contains(h,20));
 h=remove_val(h,10); assert(h->val==30); free_list(h);
 // hash table chaining with emotion words
 Node*table[BUCKETS]={0};
 const char*words[]={"joy","calm","sad","angry"};
 for(int i=0;i<4;i++){unsigned b=hash_str(words[i]); table[b]=push_front(table[b],i);}
 int total=0; for(int i=0;i<BUCKETS;i++) total+=length(table[i]);
 assert(total==4); assert(hash_str("joy")==hash_str("joy"));
 assert(contains(table[hash_str("calm")],1));
 for(int i=0;i<BUCKETS;i++) free_list(table[i]);
 assert(length(NULL)==0); printf("linked_hash 12/12 passed\n"); return 0;
}
