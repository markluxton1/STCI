#include <flint/fmpz_poly_mat.h>
#include <flint/fmpz_poly.h>
#include <stdio.h>
int main() {
    int n,m,l,g;
    if (scanf("%d%d",&n,&m)!=2) return 1;
    fmpz_poly_mat_t A,B;
    fmpz_poly_mat_init(A,n,m);
    fmpz_poly_mat_init(B,m,m);
    for (int i=0;i<n;i++) for (int j=0;j<m;j++)
        if (!fmpz_poly_read(fmpz_poly_mat_entry(A,i,j))) return 2;
    fmpz_poly_t D,G;
    fmpz_poly_init(D); fmpz_poly_init(G);
    if (scanf("%d",&l)!=1) return 3;
    while (l-->0) {
        for (int i=0;i<m;i++) {
            if (scanf("%d",&g)!=1) return 4;
            for (int j=0;j<m;j++) fmpz_poly_set(fmpz_poly_mat_entry(B,i,j),fmpz_poly_mat_entry(A,g,j));
        }
        fmpz_poly_mat_det(D,B);
        fmpz_poly_gcd(G,G,D);
        fprintf(stderr,"d=%ld gcd=%ld\n",fmpz_poly_degree(D),fmpz_poly_degree(G));
    }
    fmpz_poly_primitive_part(G,G);
    fmpz_poly_print(G);
    printf("\n");
    fmpz_poly_clear(D); fmpz_poly_clear(G);fmpz_poly_mat_clear(A);fmpz_poly_mat_clear(B);
    return 0;
}
