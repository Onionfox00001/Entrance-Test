import React from "react";
import PostForm from "./components/PostForm";
import PostList from "./components/PostList";
import "./App.css";

function App() {
  return (
    <div className="App">
      <h1>Posts App</h1>
      <PostForm />
      <PostList />
    </div>
  );
}

export default App;
