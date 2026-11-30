"""Domain 3 · Memory, state and execution (Learn module 5, units 2 to 4). Four standalone screens."""
from lib import Q, opt, lq, dq, dn, YESNO, PART

QUESTIONS = [

Q("x3-d3-memory-statements", "statements", "D3", "M5U2", "understand", docs=["memory"],
  stem="Copilot Memory is enabled for a GitHub organization named Org1, which contains two repositories named Repo1 and Repo2. User-level preferences are enabled for your account. Copilot stored a repository-level fact for Repo1 and a user-level preference for you.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "Each time Copilot retrieves the repository-level fact, the expiry period of the fact starts again.", "answer": "no",
       "explanation": "Retrieving a memory does not reset its expiry period. The period resets when Copilot upvotes the memory."},
      {"id": "s2", "statement": "When Copilot works in Repo2, it can use the repository-level fact that it stored for Repo1.", "answer": "no",
       "explanation": "Each repository-level fact belongs to one repository. Repository facts are not pooled across an organization's repositories."},
      {"id": "s3", "statement": "When you work in Repo2, Copilot can apply the user-level preference that it stored for you.", "answer": "yes",
       "explanation": "User-level preferences describe how you like to work, and they follow you between repositories."},
  ],
  explanation="Copilot Memory keeps two kinds of memory. Repository-level facts describe one codebase, are shared with its collaborators, and stay in that repository. User-level preferences describe how one person works and follow that person. Both expire after a period without reinforcement, so stale information does not linger. Only an upvote by Copilot extends the life of a memory; a retrieval does not.",
  takeaway="Repository fact = one repository, shared with its collaborators. User preference = follows you. Expiry resets on an upvote, not on a retrieval.",
  evidence=[lq("Some information should expire after a certain period, especially temporary outputs such as logs or artifacts.", "M5U2"),
            dq("stored repository facts and user preferences expire after a period without reinforcement.", "memory"),
            dq("Simply retrieving a memory does not reset this period.", "memory"),
            dq("Repository facts are not pooled across an organization's repositories.", "memory"),
            dq("describe how you personally like to work and follow you between repositories.", "memory")]),

Q("x3-d3-maintenance", "match", "D3", "M5U3", "apply", also_units=["M5U2"],
  stem="An agent works in a GitHub repository named Repo1. It uses issues, pull requests, and workflow artifacts as its memory. You are defining maintenance rules for that memory.\n\n"
       "Which maintenance rule should you apply in each situation?",
  choices=[{"id": "exp", "text": "Expiration"}, {"id": "prune", "text": "Pruning"}, {"id": "sum", "text": "Summarization"}, {"id": "reset", "text": "Reset"}],
  targets=[
      {"id": "t1", "text": "Each workflow run uploads a test report that is useful for only a few days.", "answer": "exp",
       "rationale": "Temporary outputs such as logs and artifacts should be kept for a limited time and then expire."},
      {"id": "t2", "text": "A workflow run uploaded a 2 GB artifact of build caches by mistake, and nobody needs it.", "answer": "prune",
       "rationale": "Pruning removes outdated or unnecessary artifacts and avoids large or redundant outputs."},
      {"id": "t3", "text": "A pull request has dozens of workflow runs, and future sessions need only the final decisions.", "answer": "sum",
       "rationale": "Summarization reduces the history to key points and references, such as the final decisions in the pull request description and links to the runs."},
      {"id": "t4", "text": "The product owner changed the requirements in the issue, and the earlier approach of the agent is no longer valid.", "answer": "reset",
       "rationale": "A reset prevents incorrect carryover when requirements change or assumptions are no longer valid."},
  ],
  explanation="Memory must be maintained so that it stays accurate and useful. Expiration limits how long temporary outputs are kept. Pruning removes artifacts that are outdated, unnecessary or too large. Summarization condenses a long history into decisions and references without losing traceability. A reset discards context that a change of requirements or approach has made wrong.",
  takeaway="Expiration = time limit. Pruning = remove what is useless. Summarization = keep the decisions, link the rest. Reset = the requirements changed.",
  evidence=[lq("Some memory should only be retained for a limited time.", "M5U3"),
            lq("Outdated or unnecessary artifacts should be removed to reduce clutter and avoid stale context.", "M5U2"),
            lq("Avoid storing large or redundant outputs", "M5U3"),
            lq("Detailed execution history can be reduced into summaries.", "M5U3"),
            lq("Requirements in the issue change significantly", "M5U3"),
            lq("GitHub allows manual deletion of artifacts, and deleted artifacts cannot be restored", "M5U3")]),

Q("x3-d3-delete-memory", "single", "D3", "M5U2", "apply", docs=["memory", "memory-manage"],
  stem="Copilot Memory is enabled for a GitHub repository named Repo1. Copilot stored the following repository-level fact: \"Unit tests use xUnit v2.\" Last week, the team migrated the tests of Repo1 to xUnit v3, and Copilot keeps applying the outdated fact. You have write access to Repo1.\n\n"
       "You need to stop Copilot from using the fact. What should you do?",
  options=[
      opt("a", "Wait until the fact expires, because stored facts expire after 90 days by default.", "Incorrect. Copilot keeps using the fact until then, and each upvote resets the expiry period."),
      opt("b", "Turn off memory use in your personal Copilot settings for all repositories.", "Incorrect. Disabling memory use does not delete stored memories, and it affects only the work that you start."),
      opt("c", "Tell Copilot in a session that the fact is wrong, so that the fact is hidden from the list.", "Incorrect. A memory that is hidden from the list can remain stored. A memory is removed reliably only when you delete it."),
      opt("d", "Delete the fact from the memories in the repository settings of Repo1.", "Correct. A repository-level fact that you do not want Copilot to use again should be deleted explicitly in the repository settings."),
  ],
  answer=["d"],
  explanation="Outdated memory produces stale context, so it should be removed rather than left to age out. Copilot checks a fact before it uses it, but that is a judgment, and the expiry period can be extended each time Copilot upvotes the fact. The documented way to stop a repository-level fact from being used is to delete it in the repository settings, which requires write access.",
  takeaway="Wrong repository fact → delete it in the repository settings. Expiry, personal opt-out and \"hidden\" do not remove it.",
  evidence=[lq("Outdated or unnecessary artifacts should be removed to reduce clutter and avoid stale context.", "M5U2"),
            lq("Reset rules should also be defined to handle situations where requirements change or previous assumptions are no longer valid.", "M5U2"),
            dq("has used a memory that you don't want it to use again, you should explicitly delete it from the repository settings (for a repository fact)", "memory"),
            dq("A memory disappearing from the list does not necessarily mean it has been deleted.", "memory"),
            dq("The expiry period starts when a memory is created and resets when", "memory"),
            dq("Disabling memory use does not delete stored memories.", "memory-manage")]),

Q("x3-d3-delegate", "single", "D3", "M5U4", "apply", docs=["cli-delegate"],
  stem="You use Copilot CLI in a local clone of a GitHub repository named Repo1. You work on a branch named `feature/export`, and you have unstaged changes. You must shut down your computer soon, but the agent must finish the task. The result must be a pull request into `main` that you can review later.\n\n"
       "You need to hand off the task. What should you do?",
  options=[
      opt("a", "Switch the session to autopilot mode, and enter a prompt that describes the rest of the task.", "Incorrect. Autopilot runs locally in your CLI session, so the work stops when you shut down the computer."),
      opt("b", "Run `/delegate --base main`, followed by a prompt that describes the rest of the task.", "Correct. The task moves to Copilot cloud agent, which works in the background and opens a pull request into `main`."),
      opt("c", "Run `/delegate`, followed by a prompt that describes the rest of the task.", "Incorrect. By default, the pull request targets your current branch, `feature/export`, not `main`."),
      opt("d", "Run `copilot -p` with the prompt and `--allow-all-tools` in a new terminal window.", "Incorrect. Programmatic mode also runs on your computer."),
  ],
  answer=["b"],
  explanation="Work can start in one tool and finish in another when the state lives in GitHub. `/delegate` commits your unstaged changes as a checkpoint in a new branch, and Copilot cloud agent opens a draft pull request, continues in the background, and requests your review. The pull request targets the current branch unless you add `--base`.",
  takeaway="Hand off from the CLI to the cloud: `/delegate` (or `&`). Add `--base BRANCH` when the pull request must not target the current branch.",
  evidence=[lq("An agent may start work in an IDE, continue through a CLI, and complete tasks in a GitHub-hosted environment.", "M5U4"),
            lq("Agent state should be shared using durable references, not copied context.", "M5U4"),
            dq("will ask to commit any of your unstaged changes as a checkpoint in a new branch it creates.", "cli-delegate"),
            dq("By default, the pull request targets your current branch.", "cli-delegate"),
            dq("Use autopilot when you want hands-free local execution.", "cli-delegate")]),
]
