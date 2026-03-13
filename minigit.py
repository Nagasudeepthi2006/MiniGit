from commit import Commit

class MiniGit:
    def __init__(self):
        self.commits = {}
        self.branches = {'main': None}
        self.current_branch = 'main'
        self.staging_area = {}
        self.working_directory = {}
    
    def add(self, filename, content):
        self.staging_area[filename] = content
    
    def commit(self, message):
        if not self.staging_area:
            return None
        
        parent = self.branches[self.current_branch]
        
        if parent:
            parent_commit = self.commits[parent]
            new_files = parent_commit.files.copy()
            new_files.update(self.staging_area)
        else:
            new_files = self.staging_area.copy()
        
        commit = Commit(message, new_files, parent)
        self.commits[commit.commit_id] = commit
        self.branches[self.current_branch] = commit.commit_id
        self.working_directory = new_files.copy()
        self.staging_area.clear()
        
        return commit.commit_id
    
    def log(self):
        current = self.branches[self.current_branch]
        commits = []
        
        while current:
            commit = self.commits[current]
            commits.append(commit)
            current = commit.parent
        
        return commits
    
    def checkout(self, commit_id):
        if commit_id in self.commits:
            commit = self.commits[commit_id]
            self.working_directory = commit.files.copy()
            return True
        return False
    
    def branch(self, branch_name):
        if branch_name not in self.branches:
            self.branches[branch_name] = self.branches[self.current_branch]
            return True
        return False
    
    def switch_branch(self, branch_name):
        if branch_name in self.branches:
            self.current_branch = branch_name
            if self.branches[branch_name]:
                commit = self.commits[self.branches[branch_name]]
                self.working_directory = commit.files.copy()
            else:
                self.working_directory.clear()
            self.staging_area.clear()
            return True
        return False
    
    def status(self):
        return {
            'branch': self.current_branch,
            'staged': list(self.staging_area.keys()),
            'working_files': list(self.working_directory.keys())
        }
    
    def diff(self, commit_id1, commit_id2):
        if commit_id1 not in self.commits or commit_id2 not in self.commits:
            return None
        
        files1 = self.commits[commit_id1].files
        files2 = self.commits[commit_id2].files
        
        added = {f: files2[f] for f in files2 if f not in files1}
        removed = {f: files1[f] for f in files1 if f not in files2}
        modified = {f: (files1[f], files2[f]) for f in files1 if f in files2 and files1[f] != files2[f]}
        
        return {'added': added, 'removed': removed, 'modified': modified}
