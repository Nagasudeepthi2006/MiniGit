# Mini Git

A simplified version control system implementing core Git functionality.

## Features
- Add files to staging area
- Commit changes with messages
- View commit history (log)
- Checkout specific commits
- Create and switch branches
- View repository status
- Compare commits (diff)
- SHA-1 based commit IDs

## Project Structure
```
MiniGit/
├── commit.py        # Commit data structure
├── minigit.py       # Main Git implementation
├── main.py         # Example usage
├── requirements.txt
└── README.md
```

## Usage

Run the example:
```bash
python main.py
```

Use in your code:
```python
from minigit import MiniGit

# Initialize repository
git = MiniGit()

# Add files to staging
git.add("file.txt", "Hello World")

# Commit changes
commit_id = git.commit("Initial commit")

# View history
logs = git.log()
for commit in logs:
    print(f"{commit.commit_id} - {commit.message}")

# Create branch
git.branch("feature")
git.switch_branch("feature")

# View status
status = git.status()
print(f"Branch: {status['branch']}")

# Compare commits
diff = git.diff(commit_id1, commit_id2)

# Checkout commit
git.checkout(commit_id)
```

## Commands Implemented

### add(filename, content)
Stage file for commit

### commit(message)
Create new commit with staged files

### log()
View commit history

### checkout(commit_id)
Restore files from specific commit

### branch(branch_name)
Create new branch

### switch_branch(branch_name)
Switch to different branch

### status()
View current branch and files

### diff(commit_id1, commit_id2)
Compare two commits

## How It Works

### Commits
- Each commit stores snapshot of all files
- SHA-1 hash generates unique commit ID
- Commits form linked list (parent pointers)

### Branches
- Branches are pointers to commits
- Default branch is main
- Switching branches updates working directory

### Staging Area
- Temporary storage before commit
- Cleared after successful commit

## Time Complexity
- add: O(1)
- commit: O(n) where n is file count
- log: O(c) where c is commit count
- checkout: O(n)
- branch: O(1)
- switch_branch: O(n)
- diff: O(n)
