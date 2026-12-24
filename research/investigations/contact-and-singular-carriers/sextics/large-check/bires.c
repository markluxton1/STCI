#include <string.h>
#include <flint/fmpz_mpoly.h>
#include <flint/fmpz_poly.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv){
    int n,lev=argc>1?atoi(argv[1]):0;
    char *line=NULL;size_t length=0;
    const char *vars[]={"x","y"};
    fmpz_mpoly_ctx_t ctx;
    fmpz_mpoly_ctx_init(ctx,2,ORD_LEX);
    fmpz_mpoly_t A,B,D;
    fmpz_mpoly_init(A,ctx);fmpz_mpoly_init(B,ctx);fmpz_mpoly_init(D,ctx);
    fmpz_poly_t G,H;
    fmpz_poly_init(G);fmpz_poly_init(H);
    int i=0;
    while (getline(&line,&length,stdin)>0) {
        line[strcspn(line,"\r\n")] = 0;
        if (!i++) {
            if (fmpz_mpoly_set_str_pretty(A,line,vars,ctx)) return 2;
            continue;
        }
        if (fmpz_mpoly_set_str_pretty(B,line,vars,ctx))return 3;
        if (!fmpz_mpoly_resultant(D,A,B,lev,ctx))return 4;
        if (!fmpz_mpoly_get_fmpz_poly(H,D,1-lev,ctx))return 5;
        fmpz_poly_gcd(G,G,H);
        fprintf(stderr,"d=%ld gcd=%ld\n",fmpz_poly_degree(H),fmpz_poly_degree(G));
    }
    fmpz_poly_primitive_part(G,G);
    fmpz_poly_print(G);
    printf("\n");
    fmpz_poly_clear(G);fmpz_poly_clear(H);
    fmpz_mpoly_clear(A,ctx);fmpz_mpoly_clear(B,ctx);fmpz_mpoly_clear(D,ctx);
    fmpz_mpoly_ctx_clear(ctx);free(line);
    return 0;
}
