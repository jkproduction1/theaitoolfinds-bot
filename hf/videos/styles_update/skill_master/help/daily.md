# Daily automatic video — walk the user through this

Needs: this skill saved to the user's Claude account (not only on their computer), and a paid Claude plan.

1. If there is no `launchpad/daily-task.md` yet, run `/launchpad` first (up to 5 short questions). It writes the account plan, 30
   topics, the first week and `daily-task.md`.
2. Build topic 1 with `/story` together with the user. The daily task starts with topic 2.
3. Create the scheduled task for them if you have a tool for it: name `Daily video`, once a day, prompt = the whole text of
   `launchpad/daily-task.md`. Show the name and schedule and let them confirm.
   If you cannot create it yourself, tell them: click **Scheduled** in the left sidebar of the Claude app, **New task**, paste the text you give them
   into **Prompt**, choose **Daily**, **Save**.
4. Tell them what happens next: every day a new video waits for them. They watch it, ask for changes if they want, download it
   and post it. They can pause or delete the task under **Scheduled** at any time.

Scheduled runs make captions-only videos. Never write an API key into a task prompt.
