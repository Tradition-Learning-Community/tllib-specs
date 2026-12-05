// Independent C++20 fixture: local atomic publication and external uncertainty.
// Not tllib, not a TL scientific rule or a distributed transaction.
#include <cassert>
#include <iostream>
#include <mutex>
#include <thread>
#include <atomic>
struct State { int a=0,b=0,revision=0; };
class Store {
    std::mutex mutex_;
    State state_;
public:
    State read(){std::lock_guard lock(mutex_);return state_;}
    bool publish(int expected, int a, int b){
        std::lock_guard lock(mutex_);
        if(state_.revision!=expected)return false;
        // Fixture invariant only, not a TL condition.
        if(a!=b)return false;
        state_={a,b,state_.revision+1};return true;
    }
};
int main(){
    Store s; auto base=s.read();std::atomic<int> wins{0};
    std::jthread a([&]{if(s.publish(base.revision,1,1))++wins;});
    std::jthread b([&]{if(s.publish(base.revision,2,2))++wins;});
    a.join();b.join();auto after=s.read();
    assert(wins==1 && after.revision==1 && after.a==after.b);
    assert(!s.publish(0,3,3)); // stale proposal
    assert(!s.publish(1,4,5)); // invalid pair, no partial update
    auto final=s.read();assert(final.revision==1 && final.a==after.a && final.b==after.b);
    // A fake external resource mutates, then returns an invalid response.
    int remote=0,calls=0;bool uncertain=false;
    auto invoke=[&]{++calls;++remote;return false;};
    if(!invoke())uncertain=true;
    assert(uncertain && remote==1 && calls==1);
    // A retry is not permitted by this fixture while uncertain.
    if(!uncertain)invoke();
    assert(calls==1);
    // Explicit inspection of the fake resource reconciles this specific effect.
    // Real providers need a sufficient observation and attribution protocol.
    if(remote==1)uncertain=false;
    assert(!uncertain && calls==1 && remote==1);
    std::cout<<"PASS competing proposals: exactly one commit\n"
             <<"PASS stale/invalid proposal: no partial local effect\n"
             <<"PASS external mutation with invalid reply: no implicit retry\n"
             <<"PASS explicit reconciliation in controlled fixture\n";
}
