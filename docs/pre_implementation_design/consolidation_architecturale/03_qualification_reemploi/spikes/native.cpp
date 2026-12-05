// Independent qualification spike; not tllib or a normative TL implementation.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <iostream>
#include <vector>
#include <boost/version.hpp>
#include <boost/numeric/odeint.hpp>
#include <cblas.h>
extern "C" void dsyev_(char*, char*, int*, double*, int*, double*, double*, int*, int*);
using Clock=std::chrono::steady_clock;
template<class F> double median_us(F f,int reps){
  f(); std::vector<double> times;
  for(int r=0;r<7;++r){auto t=Clock::now(); for(int j=0;j<reps;++j)f();
    times.push_back(std::chrono::duration<double,std::micro>(Clock::now()-t).count()/reps);}
  std::sort(times.begin(),times.end());return times[3];
}
int main(){
  std::cout << "boost=" << BOOST_LIB_VERSION << '\n';
  for(int n:{12,128,512}){
    std::vector<double>a(n*n),b(n*n),c(n*n),d(n*n);
    for(int i=0;i<n*n;++i){a[i]=std::sin(i*.01);b[i]=std::cos(i*.013);}
    auto standard=[&]{std::fill(c.begin(),c.end(),0.0);for(int i=0;i<n;++i)for(int k=0;k<n;++k)for(int j=0;j<n;++j)c[i*n+j]+=a[i*n+k]*b[k*n+j];};
    auto blas=[&]{cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,n,n,n,1,a.data(),n,b.data(),n,0,d.data(),n);};
    int reps=n==12?2000:n==128?30:2;
    double t1=median_us(standard,reps),t2=median_us(blas,reps),err=0,scale=0;
    for(int i=0;i<n*n;++i){err=std::max(err,std::abs(c[i]-d[i]));scale=std::max(scale,std::abs(c[i]));}
    assert(err<1e-10*std::max(1.0,scale));
    std::cout<<"gemm n="<<n<<" std_us="<<t1<<" blas_us="<<t2<<" max_abs_diff="<<err<<" four_arrays_bytes="<<4ULL*n*n*sizeof(double)<<'\n';
  }
  // Symmetric Laplacian of triangle: known eigenvalues 0,3,3.
  int n=3,lda=3,lwork=32,info=0;char job='N',uplo='U';double a[]={2,-1,-1,-1,2,-1,-1,-1,2},w[3],work[32];
  dsyev_(&job,&uplo,&n,a,&lda,w,work,&lwork,&info);
  assert(info==0 && std::abs(w[0])<1e-12 && std::abs(w[1]-3)<1e-12 && std::abs(w[2]-3)<1e-12);
  std::cout<<"lapack triangle="<<w[0]<<","<<w[1]<<","<<w[2]<<" info="<<info<<'\n';
  // ODE fixture, not scientific correction law.
  using State=std::array<double,1>;State x{1};
  auto rhs=[](const State& y,State& dy,double){dy[0]=-y[0];};
  auto stepper=boost::numeric::odeint::make_controlled(1e-10,1e-10,boost::numeric::odeint::runge_kutta_dopri5<State>{});
  auto steps=boost::numeric::odeint::integrate_adaptive(stepper,rhs,x,0.,2.,.01);
  double err=std::abs(x[0]-std::exp(-2.));assert(err<1e-8);
  std::cout<<"odeint x2="<<x[0]<<" abs_error="<<err<<" steps="<<steps<<'\n';
}
