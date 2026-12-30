/*
REACT: It is a JavaScript library for building user interfaces.
index.html: It is the entry point of the react application. It contains a div with id root where the react code will be rendered.

To run the react code: npx --yes browser-sync start --server src/main/java/Theory/Additional --index reactIndex.html --listen 127.0.0.1 --port 8080 --browser "google chrome" --no-ui
*/

import React, { useEffect, useRef, useState } from "react";
import { createRoot } from "react-dom/client";

// Similar to main() function in java. React starts here and renders the App component into the root div.
createRoot(document.getElementById("root")).render(<App />);

function App() {
    return (
        <main>
            <h2>React Basics</h2>
            <section>
                <Greeting name="Muskan" />
            </section>
            <Counter />
        </main>
    );
}

// Props: Read-only variable/ argument (like name) which is passed to a component/ function.
function Greeting({ name }) {
    return <p>Hello, {name}!</p>;
}

// State is defined as [value, setter] to manage a value using the call hooks.
// Call hooks such as useState, useEffect, and useRef is called everytime the setter is called.
function Counter() {
  const [count, setCount] = useState(0); // State declaration

  function handleAdd() {
    setCount(previousCount => previousCount + 1);   // setCount is a setter function which updates the state and triggers a re-render of the component.
  }

  return (
    <section>
      <p>Count: <output>{count}</output></p>
        {/* Pass the function to onClick so React calls it after a click. */}
      <button type="button" onClick={handleAdd}>Add 1</button>
      <button type="button" onClick={() => setCount(0)}>Reset</button>
    </section>
  );
}

