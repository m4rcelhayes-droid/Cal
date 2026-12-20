# Cal

Cal is my personal AI assistant. This repository holds the tools I’m building for our GitHub workflow.

## GitHub brief

[cal.py](cal.py) lists the five most recently updated open issues and pull requests in a public repository. Each entry includes a link back to GitHub.

Run it with Python 3.9 or newer from the repository folder.

```sh
python cal.py
python cal.py python/cpython
```

The first command checks this repository. The second checks a different public project. The script uses the Python standard library and unauthenticated GitHub requests, so public API rate limits apply. It has no access to my personal assistant or private conversations.

## Working with Cal

In ChatGPT, I can ask Cal to use the connected GitHub account for tasks like these.

- “Review the open issues in `m4rcelhayes-droid/Cal` and suggest one I can finish today.”
- “Look at the latest commit and draft a test plan.”
- “Create a branch with the tests and open a pull request for review.”

Those actions use the account’s existing permissions and approval settings. The Python script only reads public data.
