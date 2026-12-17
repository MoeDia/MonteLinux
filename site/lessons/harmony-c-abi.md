---
id: harmony-c-abi
title: Harmony, the C ABI
part: projects
order: 40
minutes: 20
needs: [harmony-data-between]
---
## idea
A pipe joins two programs. A call joins two pieces of one program: numbers go into the processor's registers, the function runs, a number comes back. For two pieces of machine code to call each other, they must agree on where the numbers go. That agreement is the ABI, and the one nearly every language speaks is C's.

```term ABI
the agreement between compiled pieces: where arguments go, where the answer comes back, what a name is
```

```term library
a shared library: a file of compiled functions, ending in .so, that programs load when they start
```

```term FFI
foreign function interface: the way a language calls a function written in another language
```

C is the common tongue. Rust declares a function as `extern "C"` and calls it. Python's `ctypes` opens the `.so` file and calls a name in it. Lua goes the other way: it is a C library made to be embedded, so a C program starts the Lua engine inside itself, hands it text and takes values back.

Neovim is that last case: a C program with a Lua engine inside. It runs your `init.lua` that way.

The price: the C ABI carries only what C has, numbers, pointers and structs of them. A string crosses as a pointer to bytes ending in 0. Who made it, and who frees it, the call does not say. The ABI checks nothing either: call with the wrong types and you get garbage or a crash.

When a program starts, the loader finds its libraries again, in the system's folders only. `LD_LIBRARY_PATH=.` adds the current folder for one run.

## example
Build one C function into a library and list what it offers to other programs.

```bash
cd ~/code/harmony
printf 'int add(int a, int b) { return a + b; }\n' > add.c
gcc -shared -fPIC -o libadd.so add.c
nm -D --defined-only --just-symbols libadd.so
```

```output
add
```

`-shared` makes a library, not a program; `-fPIC` makes code that works wherever it is loaded.

## exercise
Call the same C function from Python, then from Rust.

In `~/code/harmony`, type `nvim abi.py` and write:

```python
import ctypes

lib = ctypes.CDLL("./libadd.so")
print(lib.add(2, 3))
```

Save, quit, and run `python3 abi.py`. Then type `nvim m.rs` and write:

```rust
unsafe extern "C" {
    fn add(a: i32, b: i32) -> i32;
}

fn main() {
    println!("{}", unsafe { add(2, 3) });
}
```

Build it with `rustc -L . -l add m.rs` and run `LD_LIBRARY_PATH=. ./m`. Then run `./m` alone. Why does it fail without `LD_LIBRARY_PATH`, and why does Rust make you write `unsafe`?

```hint
Building and running are two moments. Who looks for libadd.so at each, and where?
```

```answer
python3 abi.py prints 5: Python never saw the C text, it opened a file of machine code and called a name in it.
LD_LIBRARY_PATH=. ./m prints 5. ./m alone fails with an error that libadd.so cannot be found: rustc found it while building (-L .), but at start the loader looks only in the system's folders. ldd m shows libadd.so => not found.
unsafe is there because rustc cannot check code it never saw: you vouch for the types.
```

## quiz
```quiz
q: What do Rust, Python and Lua agree on when they call a C library?
a: The C ABI.
```

```quiz
q: What does ctypes.CDLL open?
a: A shared library, a .so file.
```

```quiz
q: How does a string cross the C ABI?
a: As a pointer to bytes ending in 0.
```

## mistakes
- Forgetting `-shared`: gcc tries to build a program and stops because there is no `main`. Add `-shared -fPIC`.
- Calling with the wrong types: the ABI checks nothing, so you get garbage or a crash. Declare the exact types on both sides.
- Expecting a string to cross by itself: only a pointer crosses. Agree on who frees the bytes; the next lesson is about that.

## next
Next, memory side by side: who owns a thing, and who frees it.
