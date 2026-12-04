#!/usr/bin/env bash
set -euo pipefail
# Independent architecture fixture. No TLC-FC or product implementation.
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
mkdir -p include/p09 src consumer
cat > CMakeLists.txt <<'CMAKE'
cmake_minimum_required(VERSION 3.27)
project(p09 LANGUAGES CXX)
include(CMakePackageConfigHelpers)
add_library(base INTERFACE)
add_library(p09::base ALIAS base)
target_compile_features(base INTERFACE cxx_std_20)
target_include_directories(base INTERFACE $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include> $<INSTALL_INTERFACE:include>)
add_library(native STATIC src/state.cpp src/operation.cpp src/system.cpp)
add_library(p09::native ALIAS native)
target_link_libraries(native PUBLIC p09::base)
set_target_properties(native PROPERTIES POSITION_INDEPENDENT_CODE ON CXX_EXTENSIONS OFF)
target_compile_options(native PRIVATE -Wall -Wextra -Wpedantic -Werror)
install(TARGETS base native EXPORT p09Targets ARCHIVE DESTINATION lib)
install(DIRECTORY include/ DESTINATION include)
install(EXPORT p09Targets NAMESPACE p09:: DESTINATION lib/cmake/p09)
file(WRITE ${CMAKE_CURRENT_BINARY_DIR}/p09Config.cmake "include(\"\${CMAKE_CURRENT_LIST_DIR}/p09Targets.cmake\")\n")
install(FILES ${CMAKE_CURRENT_BINARY_DIR}/p09Config.cmake DESTINATION lib/cmake/p09)
CMAKE
cat > include/p09/system.hpp <<'CPP'
#pragma once
#include <memory>
#include <optional>
#include <string>
#include <vector>
namespace p09 {
// All names/conditions are technical fixture names, not TL science.
struct Reply { bool valid; int value; };
struct Port {
    virtual ~Port() = default;
    virtual Reply call(int) = 0;
    virtual std::optional<int> inspect() const = 0;
};
enum class Outcome { observed, missing, indeterminate, blocked };
struct Capture { std::string key; std::optional<int> value; bool uncertain; };
class System {
    struct Impl;
    std::unique_ptr<Impl> p_;
public:
    explicit System(std::string mission);
    ~System();
    void attach(std::string key, std::shared_ptr<Port> port);
    Outcome execute(const std::string& key, int input);
    bool reconcile(const std::string& key);
    std::optional<int> observation(const std::string& key) const;
    Capture capture(const std::string& key) const;
    bool can_continue(const Capture& c) const;
    std::size_t catalogue_size() const;
    std::size_t resource_count() const;
};
}
CPP
cat > src/state.hpp <<'CPP'
#pragma once
#include <map>
#include <optional>
#include <string>
namespace p09::detail {
// Pure living-state storage. No provider/dispatch include.
struct Record { std::optional<int> value; bool uncertain=false; };
class State {
    std::map<std::string,Record> records_;
public:
    void add(const std::string& key);
    Record read(const std::string& key) const;
    void observe(const std::string& key,int value);
    void mark_uncertain(const std::string& key);
};
}
CPP
cat > src/state.cpp <<'CPP'
#include "state.hpp"
namespace p09::detail {
void State::add(const std::string& key) { records_.try_emplace(key); }
Record State::read(const std::string& key) const {
    auto i=records_.find(key); return i==records_.end()?Record{}:i->second;
}
void State::observe(const std::string& key,int value) { records_.at(key)={value,false}; }
void State::mark_uncertain(const std::string& key) { records_.at(key).uncertain=true; }
}
CPP
cat > src/operation.hpp <<'CPP'
#pragma once
#include <optional>
namespace p09::detail {
// Pure interpretation of a technical reply, independent of state and ports.
std::optional<int> interpret(bool valid,int value);
}
CPP
cat > src/operation.cpp <<'CPP'
#include "operation.hpp"
namespace p09::detail {
std::optional<int> interpret(bool valid,int value) {
    if(!valid)return std::nullopt;
    return value;
}
}
CPP
cat > src/system.cpp <<'CPP'
#include <p09/system.hpp>
#include "state.hpp"
#include "operation.hpp"
#include <array>
#include <map>
#include <stdexcept>
#include <utility>
namespace p09 {
struct System::Impl {
    const std::string mission;
    const std::array<int,2> catalogue{1,2}; // fixed dummy operation inventory
    detail::State state;
    std::map<std::string,std::shared_ptr<Port>> ports;
    explicit Impl(std::string m):mission(std::move(m)){}
};
System::System(std::string mission):p_(std::make_unique<Impl>(std::move(mission))){}
System::~System()=default;
void System::attach(std::string key,std::shared_ptr<Port> port) {
    if(!port || p_->ports.contains(key)) throw std::invalid_argument("invalid fixture resource");
    p_->state.add(key); p_->ports.emplace(std::move(key),std::move(port));
}
Outcome System::execute(const std::string& key,int input) {
    const auto it=p_->ports.find(key);
    if(it==p_->ports.end())return Outcome::missing;
    if(p_->state.read(key).uncertain)return Outcome::blocked;
    // This fixture assumes synchronous, single-threaded, non-reentrant calls.
    // Preserve uncertainty for any invalid/throwing potentially mutating call.
    try {
        auto reply=it->second->call(input);
        if(auto v=detail::interpret(reply.valid,reply.value)) {
            p_->state.observe(key,*v); return Outcome::observed;
        }
    } catch (...) { /* technical fixture; no retry */ }
    p_->state.mark_uncertain(key); return Outcome::indeterminate;
}
bool System::reconcile(const std::string& key) {
    auto it=p_->ports.find(key);
    if(it==p_->ports.end() || !p_->state.read(key).uncertain)return false;
    // Fake port inspection is assumed sufficient ONLY in this controlled fixture.
    auto v=it->second->inspect(); if(!v)return false;
    p_->state.observe(key,*v);return true;
}
std::optional<int> System::observation(const std::string& key) const {return p_->state.read(key).value;}
Capture System::capture(const std::string& key) const {
    auto r=p_->state.read(key); return {key,r.value,r.uncertain};
}
bool System::can_continue(const Capture& c) const {
    // Availability check, not exact restoration or proof of compatibility.
    return !c.uncertain && p_->ports.contains(c.key);
}
std::size_t System::catalogue_size() const {return p_->catalogue.size();}
std::size_t System::resource_count() const {return p_->ports.size();}
}
CPP
cat > consumer/CMakeLists.txt <<'CMAKE'
cmake_minimum_required(VERSION 3.27)
project(consumer LANGUAGES CXX)
find_package(p09 CONFIG REQUIRED)
add_executable(consumer main.cpp)
target_link_libraries(consumer PRIVATE p09::native)
set_target_properties(consumer PROPERTIES CXX_EXTENSIONS OFF)
target_compile_options(consumer PRIVATE -Wall -Wextra -Wpedantic -Werror)
enable_testing()
add_test(NAME installed_consumer COMMAND consumer)
CMAKE
cat > consumer/main.cpp <<'CPP'
#include <p09/system.hpp>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
using p09::Outcome;
void check(bool ok,const char* text){if(!ok)throw std::runtime_error(text);std::cout<<"PASS "<<text<<'\n';}
struct Model final:p09::Port {
    int multiplier, calls=0, value=0; bool invalid=false;
    explicit Model(int m):multiplier(m){}
    p09::Reply call(int x) override {++calls;value=multiplier*x;return {!invalid,value};}
    std::optional<int> inspect() const override {return value;}
};
int main(){
    p09::System s("open mission fixture; no known solution supplied");
    auto a=std::make_shared<Model>(2), b=std::make_shared<Model>(3);
    s.attach("a",a); auto n=s.catalogue_size(); s.attach("b",b);
    check(n==s.catalogue_size() && s.resource_count()==2,"fixed catalogue, evolving resource bindings");
    check(s.execute("missing",1)==Outcome::missing && a->calls==0 && b->calls==0,"missing capability has no fallback");
    check(s.execute("a",4)==Outcome::observed && s.observation("a")==8 && b->calls==0,"explicit target a");
    check(s.execute("b",4)==Outcome::observed && s.observation("b")==12 && a->calls==1,"explicit target b, same port interface");
    a->invalid=true;
    check(s.execute("a",5)==Outcome::indeterminate && a->value==10 && s.observation("a")==8,"invalid response after mutation preserves prior observation");
    check(s.execute("a",5)==Outcome::blocked && a->calls==2,"no blind retry");
    auto uncertain=s.capture("a");
    check(uncertain.uncertain && !s.can_continue(uncertain),"capture retains unresolved effect");
    check(s.execute("b",5)==Outcome::observed && s.observation("b")==15,"independent resource can proceed");
    check(s.reconcile("a") && s.observation("a")==10 && a->calls==2,"explicit inspection, no reinvocation");
    auto captured=s.capture("a"); p09::System fresh("another fixture");
    check(!captured.uncertain && !fresh.can_continue(captured),"missing dependency prevents availability check");
    fresh.attach("a",a);
    check(fresh.can_continue(captured),"availability check after explicit binding; not exact restore");
}
CPP
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$work/install" >/dev/null
cmake --build build >/dev/null
cmake --install build >/dev/null
cmake -S consumer -B consumer-build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$work/install" >/dev/null
cmake --build consumer-build >/dev/null
ctest --test-dir consumer-build --output-on-failure >/dev/null
printf 'PASS separate native library and installed CMake consumer\n'
./consumer-build/consumer
if ldd consumer-build/consumer | grep -qi python; then exit 1; fi
printf 'PASS no Python shared library in installed consumer ldd\n'
