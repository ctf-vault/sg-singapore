#include <stdio.h>
#include <stdlib.h>
#include <signal.h>

void flag() {
    char flag[100];
    FILE *f = fopen("flag.txt", "r");
    fgets(flag, 100, f);
    printf("%s\n", flag);
    fclose(f);
    exit(0);
}

void flower_shop() {
    char customer_name[100];

    signal(SIGSEGV, flag);

    printf("🌸 Welcome to the Bloom & Boom Flower Shop! 🌸\n");
    printf("What name should we put on the bouquet tag? ");
    gets(customer_name);  
    printf("Lovely! We'll prepare the flowers for %s right away.\n", customer_name);
}

int main() {
    setvbuf(stdin, 0, 2, 0);
    setvbuf(stdout, 0, 2, 0);
    flower_shop();
    return 0;
}
