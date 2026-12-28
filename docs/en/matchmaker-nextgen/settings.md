# Settings

Settings is where you set up this laptop and your rules: the rules, an ad-hoc tournament, the displays, and more. The match keeps running behind the window. Changes apply at once, and rules wait for the next new match.

## What you can do here {#what}

- Open Settings from the board, and move between its tabs.
- Choose, copy, import, export and delete rules, and open them in the rule builder.
- Run a small tournament on this laptop: enter the churches, teams and quizzers, lay out the rounds, play each match, and see the standings.

## Open Settings {#open}

Press the **Settings** button on the board, or press ++ctrl+k++ and type what you want to change: Ctrl+K finds any setting. Press ++esc++, or the **Close** button, to close it.

![The Settings window over the board, with the tabs on the left in their three groups and the Rules tab open.](../assets/en/settings-window.png)

The tabs are in a list on the left, in three groups:

- This room: **Practice team**, **Equipment**, **Displays** and **Sounds and recording**.
- Matches: **Rules**, **Ad-hoc tournament** and **Tournament room**.
- App: **Account**, **Language** and **Help and feedback**.

The rest of this page has one section for each tab. A tab whose help is not written yet says so. Press ++f1++ on a tab to open its section.

## Rules {#rules}

The **Rules** tab lists the rules on this laptop: the official rules first, then the rules of the organizations, then the ones you made. Each row shows the name, where the rules are **From**, and their **Version**. The row of the rules of the match that is running says **In this match**.

![The Rules tab with the three buttons above the list, the list of rules ending with Church League picked, and Edit, Copy, Export and Delete under the list.](../assets/en/settings-rules.png)

Rules are chosen when you start a match with New match, and they stay pinned to that match: a match keeps its rules, even if you change them later. Settings only keeps the list.

### Make rules {#rules-make}

Above the list:

- **New from a template** makes rules of your own from a template and adds them to the list.
- **Import…** reads rules from a file. If something in the file could not be carried over, **What was not carried over** lists it. A file with a problem still comes in, and Error Check lists the problem.
- **Get from the library** opens the **Rules library**. Pick an organization (**Official** is the first), then press **Download** on a row to keep the rules on this laptop, or **Update** when a newer version is in the library. No sign-in is needed. **← All organizations** goes back to the list of organizations.

### Work with a row {#rules-row}

Press a row to pick it. Buttons for it appear under the list:

- **Edit** opens your own rules in the rule builder. **View** opens any other rules there, and your own rules while a match is running. See [the rule builder](rules.md#builder).
- **Copy** makes rules of your own from the picked rules.
- **Export** saves the rules to a file you can send to someone else.
- **Delete** removes rules of your own. A line says what was deleted, with an **Undo** button to bring them back.

While a match is running, the tab says which rules and version the match uses. Rules can't be made, copied, imported or deleted during a match.

A row for rules from a newer version of the app is dimmed, and says **Update the app to use these rules**.

To look up one rule in plain words, with no change, use the rule lookup (see [Look up a rule](rules.md#lookup)).

## Ad-hoc tournament {#adhoc}

An ad-hoc tournament is a small tournament for a few churches meeting on a Saturday. You enter the churches, teams and quizzers, lay out the rounds by hand, and play each match from here. It runs on one laptop: the rooms are names on the schedule, and nothing goes to other laptops, Kiosk or Swordful. MatchMaker Director does pairings, stages and Kiosk.

It needs no ACME account.

With no tournament on the laptop, the tab says **No ad-hoc tournament on this laptop**. Press **New tournament** to start one.

![The Ad-hoc tournament tab with no tournament, and the New tournament button.](../assets/en/adhoc-empty.png)

### The top row {#adhoc-top}

Once a tournament is open, the top row has:

- **Tournament**: the name. A tournament needs a name.
- **Open tournament**: a list, when this laptop holds more than one.
- **Rules**: the rules for every match of the tournament.
- **New tournament**, **Export results**, **Save** and **Delete tournament**.

Every change waits in the tournament until you press **Save**, and the line under the row says **Unsaved changes.** When you close the window, or open another tournament, with changes that are not saved, the app asks whether to save them, with **Save**, **Don’t save** and **Cancel**.

**Delete tournament** asks first, in place, whether to delete the tournament with its schedule and scores. Exported files stay. Press **Delete** to confirm, or **Cancel**.

**Export results** saves the standings as a spreadsheet file, in Documents, NextGEN, Exports.

The tournament has three pages: **Participants**, **Schedule** and **Standings**.

### Participants {#adhoc-people}

Participants has three lists side by side: **Churches**, **Teams** and **Quizzers**.

![The Participants page with the three lists, each with its Add row under it.](../assets/en/adhoc-participants.png)

- Each list has its own add row. Type a name, pick the church or the team it belongs to, and press **Add**. A quizzer is a first name and a last initial.
- Press **Delete** on a row to delete it from the tournament. The row asks first, in place, and says what else goes with it.
- For the quizzers, **Filter by church**, **Filter by team** and **Search** narrow the list. A line says how many show.
- The round figure on a quizzer opens the avatar picker, the same gallery the practice team uses. **No avatar** clears it.
- **Bring in from the practice list** brings in the practice quizzers who are Active. Tick one or several, pick **Onto team**, and press the button that says Bring in and how many you chose. They keep their avatars, and the practice list stays as it is. Quizzers who are already in are marked **Already in**.

### Schedule {#adhoc-schedule}

Schedule lays out the day: which teams play which, where and when. You set every match by hand.

![The Schedule page with the day's settings on top, the grid of matches by round and room, and a match picked.](../assets/en/adhoc-schedule.png)

At the top:

- **Rooms**, **Rounds** and **Teams in a match** set the size of the grid.
- **First match** is the time of the first round, and **Minutes a match** is how long each lasts. Rounds start 5 minutes after the one before ends.
- **This laptop plays** is the room of this laptop. Only the matches of this room have a **Play** button here.

A band over the grid says what is playing now in this room, or what is next, with its teams and its time, how far behind the day is or how long until it starts, and a **Final round** chip in the last round. With every match of the room played, it points to Standings.

**Matches by round and room** is the grid: one column for each room, one row for each round, and a cell for each match with its teams and its status: **Drop teams here**, **Not played**, **Playing now**, **Started**, **Final** or **Log not found**.

To put a team in a match:

- Drag the team's chip onto the match, or
- Press ++enter++ on a chip to pick it up, then ++enter++ on a match to put it down, or
- Pick a match, press **Add a team…** on the right, and choose the team.

A match needs at least 2 teams. Press **Take out** to take a team out of a match. A match that has been played keeps its teams.

The match you pick shows its round, room, time and status on the right. Press **Play** to open the match on the quizmaster's screen with these teams' quizzers on the bench. New match and the practice list are hidden there. A match that was started has **Resume**, and a match that was played has **Review**. When an earlier match of the room is still open, finish it first.

### Standings {#adhoc-standings}

Standings works out the places from the matches played, so there is nothing to save. A line says how many matches are done, for example after 3 of 4 matches.

![The Standings page with the tables Teams and Quizzers side by side.](../assets/en/adhoc-standings.png)

- **Teams** has one row for each team: its place **#**, **Team**, **Played**, **Points** and **Average**, the points over the matches played.
- **Quizzers** has one row for each quizzer: its place **#**, **Quizzer**, **Team**, **Points**, **Correct** and **Errors**.
- Press a column heading to sort by it. Numbers sort the most first, and names A to Z. Press again to reverse. The place **#** is always the place by points.

When a match ends, or a correction in Review reopens it, the page works out the standings again.

## Displays {#displays}

The **Displays** tab is for which screen shows what, each display's look, and the animations. It has its own page: [Displays and room windows](displays.md).

## Practice team {#practice}

The **Practice team** tab is for the quizzers who practice on this laptop.

The list is saved on this computer. If the saved list is damaged, NextGEN keeps a copy of it when it saves a new one. A kept copy may hold quizzers' names. NextGEN deletes it after about 30 days when you use NextGEN every day, and after a few openings when you use it seldom. Removing any quizzer deletes it at once. If a copy that may hold the removed name is still on this computer, NextGEN says so, and the tab shows a line until it can delete the copy.

## Equipment {#equipment}

The **Equipment** tab is for the Interface or Console that is plugged in, the pads, how each team is wired, and updates.

## Sounds and recording {#sounds}

The **Sounds and recording** tab is for the theme, the sound of each event, and recording the reading and the answers. The recording part has its own page: [Recordings](recordings.md).

## Tournament room {#room}

The **Tournament room** tab is for joining the room of a tournament run from the head table, and for leaving it. It has its own page: [Tournament room](tournament-room.md).

## Account {#account}

The **Account** tab is for your ACME account. A single match, an ad-hoc tournament and a tournament room need none.

## Language {#language}

The **Language** tab is for the language of the app on this computer.

## Help and feedback {#help}

The **Help and feedback** tab is for help, what's new, feedback and updates. Press ++f1++ anywhere to open the help for the screen you are on.
