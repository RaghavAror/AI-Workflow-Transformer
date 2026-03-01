
from github import Github, Auth
import pandas as pd
from datetime import datetime

def main():
    TOKEN = "...."
    REPO_NAME = "...."

    auth = Auth.Token(TOKEN)
    g = Github(auth=auth)
   
    repo = g.get_repo(REPO_NAME)

    data = []

    print("Fetching repo...")

    issues = repo.get_issues(state="all")

    count = 0

    for issue in issues:

        if issue.pull_request is not None:
            continue   # skip PRs for now 

        case_id = f"ISSUE_{issue.number}"

        # --- issue created ---
        data.append({
            "case_id": case_id,
            "activity": "issue_created",
            "timestamp": issue.created_at,
            "resource": issue.user.login
        })

        # --- assignments ---
        for assignee in issue.assignees:
            data.append({
                "case_id": case_id,
                "activity": "assigned",
                "timestamp": issue.created_at,
                "resource": assignee.login
            })

        # --- labels ---
        for label in issue.labels:
            data.append({
                "case_id": case_id,
                "activity": f"label_{label.name}",
                "timestamp": issue.created_at,
                "resource": "system"
            })

        # --- comments ---
        comments = issue.get_comments()
        for comment in comments:
            data.append({
                "case_id": case_id,
                "activity": "comment_added",
                "timestamp": comment.created_at,
                "resource": comment.user.login
            })

        # --- timeline events (assignment changes, reopen, etc.) ---
        try:
            events = issue.get_timeline()
            for ev in events:

                if ev.event == "assigned":
                    data.append({
                        "case_id": case_id,
                        "activity": "assigned",
                        "timestamp": ev.created_at,
                        "resource": ev.actor.login if ev.actor else "unknown"
                    })

                elif ev.event == "labeled":
                    data.append({
                        "case_id": case_id,
                        "activity": f"label_added",
                        "timestamp": ev.created_at,
                        "resource": ev.actor.login if ev.actor else "unknown"
                    })

                elif ev.event == "unlabeled":
                    data.append({
                        "case_id": case_id,
                        "activity": f"label_removed",
                        "timestamp": ev.created_at,
                        "resource": ev.actor.login if ev.actor else "unknown"
                    })

                elif ev.event == "closed":
                    data.append({
                        "case_id": case_id,
                        "activity": "issue_closed",
                        "timestamp": ev.created_at,
                        "resource": ev.actor.login if ev.actor else "unknown"
                    })

                elif ev.event == "reopened":
                    data.append({
                        "case_id": case_id,
                        "activity": "issue_reopened",
                        "timestamp": ev.created_at,
                        "resource": ev.actor.login if ev.actor else "unknown"
                    })

        except:
            pass   # timeline may fail without preview header

        # --- final closed fallback ---
        if issue.closed_at:
            data.append({
                "case_id": case_id,
                "activity": "issue_closed",
                "timestamp": issue.closed_at,
                "resource": issue.user.login
            })

        count += 1
        if count % 20 == 0:
            print(f"Processed {count} issues")

        if count >= 200:   
            break

    df = pd.DataFrame(data)

    # sort events properly
    df = df.sort_values("timestamp")

    df.to_csv("event_log.csv", index=False)

    print("\nEvent log saved!")
    print("Total events:", len(df))

if __name__ == "__main__":
    main()
