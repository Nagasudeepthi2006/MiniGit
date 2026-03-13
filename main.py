from minigit import MiniGit
import time

def main():
    print("Mini Git Version Control System")
    print()
    
    git = MiniGit()
    
    print("Adding files to staging area...")
    git.add("file1.txt", "Hello World")
    git.add("file2.txt", "Python is awesome")
    print("Files staged")
    print()
    
    print("Creating first commit...")
    commit1 = git.commit("Initial commit")
    print(f"Commit created: {commit1}")
    print()
    
    print("Modifying files...")
    git.add("file1.txt", "Hello World Updated")
    git.add("file3.txt", "New file added")
    commit2 = git.commit("Updated file1 and added file3")
    print(f"Commit created: {commit2}")
    print()
    
    print("Commit history:")
    logs = git.log()
    for commit in logs:
        print(f"  {commit.commit_id} - {commit.message}")
    print()
    
    print("Current status:")
    status = git.status()
    print(f"  Branch: {status['branch']}")
    print(f"  Working files: {status['working_files']}")
    print()
    
    print("Creating new branch...")
    git.branch("feature")
    git.switch_branch("feature")
    print(f"Switched to branch: feature")
    print()
    
    print("Making changes in feature branch...")
    git.add("feature.txt", "Feature implementation")
    commit3 = git.commit("Added feature file")
    print(f"Commit created: {commit3}")
    print()
    
    print("Switching back to main branch...")
    git.switch_branch("main")
    status = git.status()
    print(f"Current branch: {status['branch']}")
    print(f"Working files: {status['working_files']}")
    print()
    
    print("Comparing commits...")
    if commit1 and commit2:
        diff = git.diff(commit1, commit2)
        if diff:
            print(f"  Added: {list(diff['added'].keys())}")
            print(f"  Modified: {list(diff['modified'].keys())}")
            print(f"  Removed: {list(diff['removed'].keys())}")

if __name__ == "__main__":
    main()
