package main

import (
	"errors"
	"fmt"
	"math"
) // fmt: format strings, math: mathematical functions, errors: error handling

/*
Golang: An open source programming language for writing simple, reliable, and efficient software with in-built concurrency support.

- `package main` defines executable program, and `main()` is the entry point.
- To run go file: go run filename.go  {go run src/main/java/Theory/Additional/goBasic.go}

Goroutines: Lightweight concurrent functions managed by Go runtime. Channels are used for communication between goroutines, mutexes for protecting shared data and context for managing goroutine lifecycles.
*/

func main() {
	var num = 3        // num := 3  // variable declaration; its an error if variable declared but not used.
	const pi = math.Pi // constant/ unchangeable value declaration

	u := User{name: "John", age: 30} // struct declaration i.e. custom data type
	fmt.Println("User: ", u.name, u.age)

	for i := 1; i <= 5; i++ {
		fmt.Println("Hello World!", num, pi)
	} // for loop

	for num < 5 {
		num++
	} // no while loop in golang

	// if else condition
	if num > 0 {
		fmt.Println("Num is positive")
	} else {
		fmt.Println("Num is non-positive")
	} // bracket before else in same line is mandatory

	switch num { // switch case
	case 1:
		fmt.Println("Num is one")
	case 2:
		fmt.Println("Num is two")
	default:
		fmt.Println("Num is neither one nor two")
	}

	calcRes1, calcRes2 := calc(2, 3) // Multiple Return Function call
	fmt.Println("Calc Results: ", calcRes1, calcRes2)

	q := Speak("World") // interface method call
	fmt.Println("Interface usage: ", q)

	var arr = [3]int{13, 27, 93} // array declaration
	for i := 0; i < len(arr); i++ {
		fmt.Println("Array element: ", arr[i])
	}

	arr2 := []int{1, 2, 3, 4}
	arr2 = append(arr2, 5) // slice: dynamic array
	for i := 0; i < len(arr2); i++ {
		fmt.Println("Slice element: ", arr2[i])
	}

	var myMap = make(map[string]int)
	myMap["Alice"] = 25
	myMap["Bob"] = 30      // map declaration
	delete(myMap, "Alice") // delete map element
	for key := range myMap {
		fmt.Println("Map element: ", key, myMap[key])
	}

	// custom error/ error handling means returning errors as values and handling them explicitly.
	e1 := errors.New("Not Found")
	e2 := errors.New("Not Found")
	if e1.Error() == e2.Error() {
		fmt.Println("Custom Error: ", e1)
	} // error comparison
}

/*  * In function, variables are callByValue by default and for callByReference use pointer. There is no implicit pointer like java.
 * functionName with capital letter (like Calc()) is public i.e. accessible from other packages; else private. */
func calc(a int, b int) (int, int) { // func functionName(param1 type, param2 type) (returnType1, returnType2)
	res1 := a + b
	res2 := a * b
	return res1, res2
}

// Struct is a custom data type. Go has no java style classes; structs + methods are used instead.
type User struct {
	name string
	age  int
}

/* Interface means any type having these methods automatically implements them. */
type Speaker interface { // interface declaration
	Speak() string
}

func Speak(s string) string { // method declaration for struct User
	return "Hello, my name is " + s
}
