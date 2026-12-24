#include <flint/fmpz.h>
#include <flint/fmpz_poly.h>
#include <flint/fmpz_poly_mat.h>
#include <flint/fmpz_poly_factor.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
 fmpz_poly_t g,t,r;
 fmpz_poly_init(g);fmpz_poly_init(t);fmpz_poly_init(r);
 fmpz_t x;
 fmpz_init(x);
 for(int i=1;i<argc;i++) {
  FILE *f=fopen(argv[i],"r");if(!f)return 1;
  int n,d; if(fscanf(f,"%d",&n)!=1)return 2;
  fmpz_poly_mat_t A;
  fmpz_poly_mat_init(A,n,n);
  for(int j=0;j<n;j++)for(int k=0;k<n;k++){
   if(fscanf(f,"%d",&d)!=1)return 3;
   for(int l=0;l<d;l++){
    if(!fmpz_fread(f,x))return 4;
    fmpz_poly_set_coeff_fmpz(fmpz_poly_mat_entry(A,j,k),l,x);
   }
  }
  fmpz_poly_mat_det(t,A);
  fmpz_poly_mat_clear(A);
  if(fmpz_poly_is_zero(t))return 5;
  fmpz_poly_gcd(g,g,t);
  fmpz_poly_primitive_part(g,g);
  printf("%s det %ld gcd %ld\n",argv[i],fmpz_poly_degree(t),fmpz_poly_degree(g));fflush(stdout);
 }
 fmpz_poly_factor_t FF;
 fmpz_poly_factor_init(FF);
 fmpz_poly_factor(FF,g);
 for(int i=0;i<FF->num;++i){
  fmpz_poly_print_pretty(FF->p+i,"p");printf(" exp %ld\n",FF->exp[i]);
 }
}
