#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Arrays are contiguous memory; a[i] is *(a+i). Pointers carry an address + type.
static int sum(const int *a, int n) { int s=0; for(int i=0;i<n;i++) s+=*(a+i); return s; }
static int max_of(const int *a, int n) { int m=a[0]; for(int i=1;i<n;i++) if(a[i]>m) m=a[i]; return m; }
static void bubble(int *a, int n) { for(int i=0;i<n;i++) for(int j=0;j+1<n-i;j++) if(a[j]>a[j+1]){int t=a[j];a[j]=a[j+1];a[j+1]=t;} }
static int my_strlen(const char *s) { int n=0; while(*(s+n)!='\0') n++; return n; }
static void reverse(char *s) { int n=my_strlen(s); for(int i=0;i<n/2;i++){char t=s[i];s[i]=s[n-1-i];s[n-1-i]=t;} }

int main(void) {
    int passed = 0;
    int scores[] = {1,-1,1,1,0,-1,1};            // emotion-cue scores (Xiaoyou HCI sync)
    int n = (int)(sizeof(scores)/sizeof(scores[0]));
    assert(n==7); passed++;
    assert(sum(scores,n)==2); passed++;
    assert(max_of(scores,n)==1); passed++;
    assert(*(scores+2)==scores[2]); passed++;      // pointer arithmetic == indexing
    int *p = scores; assert(p[0]==1 && *(p+1)==-1); passed++;
    int sorted[] = {5,2,9,1,7}; bubble(sorted,5);
    assert(sorted[0]==1 && sorted[4]==9); passed++;
    char word[] = "warm"; assert(my_strlen(word)==4); passed++;
    reverse(word); assert(strcmp(word,"mraw")==0); passed++;
    int *heap = malloc(4*sizeof(int)); assert(heap!=NULL); passed++;
    for(int i=0;i<4;i++) heap[i]=(i+1)*(i+1);
    assert(sum(heap,4)==30); passed++;
    free(heap); heap=NULL; assert(heap==NULL); passed++;
    int grid[2][3] = {{1,2,3},{4,5,6}}; assert(grid[1][2]==6); passed++;
    printf("arrays_memory: %d/12 passed\n", passed);
    return 0;
}
