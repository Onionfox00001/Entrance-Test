# Posts App — React + Redux

A React-Redux application that fetches and displays posts from the [JSONPlaceholder](https://jsonplaceholder.typicode.com/posts) API and allows users to add new posts via a form.

## Features

- Fetches posts from `https://jsonplaceholder.typicode.com/posts` on load
- Displays all posts in a clean card list
- `PostForm` component to create new posts (title + body)
- Redux Toolkit (`createSlice` + `createAsyncThunk`) for all state and async logic
- Loading and error states handled in the UI

## Project Structure

```
src/
  app/
    store.js  # Redux store
  features/
    posts/
      postsSlice.js  # Posts slice (fetchPosts + addPost thunks)
  components/
    PostForm.js  # Form to add a new post
    PostList.js  # Displays the list of posts
  App.js
  index.js
```

## Getting Started

### Prerequisites

- Node.js >= 14
- npm >= 6

### Installation

```bash
npm install
```

### Run in development

```bash
npm start
```

Open http://localhost:3000 in your browser.

### Build for production

```bash
npm run build
```

## Tech Stack

## Library and Purpose
1. React 18  UI framework 
2. Redux Toolkit State management + async thunks
3. React-Redux, React bindings for Redux 
4. JSONPlaceholder, Mock REST API

## Usage

1. The app automatically fetches 100 posts from the API on load.
2. Use the **Add New Post** form at the top to submit a new post (title + body required).
3. The new post appears at the top of the list immediately after submission.
