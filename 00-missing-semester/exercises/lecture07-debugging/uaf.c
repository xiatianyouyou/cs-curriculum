#include <stdlib.h>
#include <stdio.h>
int main(void){char *p=malloc(8); p[0]='x'; free(p); printf("%c\n",p[0]);return 0;}
