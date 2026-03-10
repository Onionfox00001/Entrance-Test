# BuleOC Test

Solutions for 3 coding tasks. Tasks 1 and 2 are written in Python, Task 3 is a React + Redux web application.

---

## Folder Structure

- Task 1 — task1.py, test_task1.py
- Task 2 — task2.py, test_task2.py
- Task 3 — task3/ (React app)

---

## Task 1 — String Length Frequency

### Objective
Find all strings in an array whose length is the most frequently occurring length.

### How it works

1. Count how many times each string length appears using `Counter`.
2. Find the highest frequency count.
3. Collect every length that matches that count (handles ties).
4. Return only the strings whose length is in that set.

### Example

```
Input:  ['a', 'ab', 'abc', 'cd', 'def', 'gh']
Lengths: [1,   2,    3,    2,    3,     2  ]

Length frequencies:
  1 → appears 1 time
  2 → appears 3 times  ← most frequent
  3 → appears 2 times

Output: ['ab', 'cd', 'gh']
```

### Edge Cases Handled

- Empty array → returns `[]`
- All strings same length → returns the full array
- Tie between two lengths → returns strings from both lengths
- All different lengths → returns the full array (all tied at 1)
- Single string → returns that string

### How to Run

```bash
cd "Task 1"
python3 task1.py
python3 -m unittest test_task1 -v
```

---

## Task 2 — Sum of Top Two Integers

### Objective
Return the sum of the two largest integers in an array, without sorting.

### How it works

Uses a single loop instead of sorting. Tracks two variables — `first` (largest so far) and `second` (second largest so far):

1. If the current number is bigger than `first`, the old `first` becomes `second` and this number becomes `first`.
2. If it is only bigger than `second`, it replaces `second`.
3. Return `first + second`.

### Example

```
Input: [1, 4, 2, 3, 5]

  num=1 → first=1,  second=-inf
  num=4 → first=4,  second=1
  num=2 → first=4,  second=2
  num=3 → first=4,  second=3
  num=5 → first=5,  second=4

Output: 5 + 4 = 9
```

### Edge Cases Handled

- Less than 2 elements → raises `ValueError`
- Duplicate largest values e.g. `[3, 3, 1]` → returns `6`
- All negative numbers → works correctly
- Mix of negative and positive → works correctly

### How to Run

```bash
cd "Task 2"
python3 task2.py
python3 -m unittest test_task2 -v
```

---

## Task 3 — React + Redux Posts App

### Objective
A web app that fetches posts from a public API and lets the user add new posts.

- API: `https://jsonplaceholder.typicode.com/posts`
- React handles the UI
- Redux handles the shared state (posts list, loading)

### How to Run

```bash
cd "Task 3/task3"
npm install
npm start
```

Open `http://localhost:3000` in your browser.

---

### Project Structure

- `store.js` — creates the Redux store
- `postsSlice.js` — defines the state and actions
- `PostList.js` — fetches and displays posts
- `PostForm.js` — form to add a new post
- `App.js` — root component
- `index.js` — entry point, wraps the app in Redux Provider

---

### How Redux Works in This App

Redux stores the posts data in one central place called the **store**. Components do not hold the data themselves — they read from and write to the store.

The flow:

```
User does something
    → component calls dispatch(action)
    → reducer updates the state in the store
    → component re-renders with the new state
```

---

### File-by-File Explanation

#### `store.js`
Sets up the Redux store and connects the posts reducer.

```js
const store = configureStore({
  reducer: {
    posts: postsReducer,
  },
});
```

The posts data will live at `state.posts` inside the store.

---

#### `postsSlice.js`
Defines the state shape and the three actions that can change it.

```js
initialState: {
  posts: [],       // list of posts
  loading: false,  // true while fetching from API
}
```

- `setLoading` — turns the loading message on or off
- `setPosts` — fills the list with posts from the API
- `addPost` — adds a new post to the top of the list

---

#### `PostList.js`
Fetches posts from the API when the component first loads, then displays them.

```js
useEffect(() => {
  dispatch(setLoading(true));
  fetch("https://jsonplaceholder.typicode.com/posts")
    .then((res) => res.json())
    .then((data) => {
      dispatch(setPosts(data));
      dispatch(setLoading(false));
    });
}, [dispatch]);
```

- `useEffect` with `[dispatch]` runs once when the component mounts.
- `setLoading(true)` shows the loading message while waiting for the API.
- `setPosts(data)` saves the fetched posts into the Redux store.
- `useSelector` is used to read `posts` and `loading` from the store.

---

#### `PostForm.js`
Lets the user type a title and body, then add the post to the list.

```js
const newPost = {
  id: Date.now(),
  title: title,
  body: body,
};
dispatch(addPost(newPost));
```

- `Date.now()` creates a unique ID based on the current timestamp.
- `dispatch(addPost(newPost))` sends the post to the Redux store, which adds it to the top of the list.
- The form fields are cleared after submit.

---

#### `index.js`
Wraps the entire app in `<Provider>` so every component can access the Redux store.

```js
<Provider store={store}>
  <App />
</Provider>
```

Without `<Provider>`, `useSelector` and `useDispatch` would not work.

---

### Technologies Used

- React 18 — building UI with components
- Redux Toolkit — managing shared state
- React-Redux — connecting React to Redux
- JSONPlaceholder — free fake REST API
- Create React App — project setup
