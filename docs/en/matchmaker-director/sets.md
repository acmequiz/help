# Question sets

Question sets is where the questions for the event's matches are made. Your organization grants you collections of questions in the Question Editor. Here you bring those grants down to this computer, make a set of questions for each round or match of a stage, and keep each room's spare questions topped up. The rooms get the sets with the next package or revision.

## What you can do here {#what}

- Sync, to bring down the grants the Question Editor has given you.
- Make the sets of a stage once its matches are on the schedule.
- Look at a set and its questions before a match plays it.
- Remake a set that has not been played, for example after a new release changed a question.
- Watch each room's spares, and top them up by hand when one cannot top up by itself.

## The three tabs and the status line {#tabs}

The screen has three tabs: **Granted**, **Sets** and **Spares**. Use ++left++ and ++right++ to move between them. A small count on **Sets** or **Spares** says how many sets or rooms need you. A dot on **Granted** says there is news about a grant.

Beside the tabs, the status line says when this computer last synced and when the grants were last checked. Press **Sync** to sync now. Sync needs the internet and a signed-in account, and the button is off without them; the line says so.

!!! screenshot "director-sets-tabs"
    The Question sets screen with its three tabs and the status line with Sync.

Two bands can show above the tabs. One says this computer cannot keep granted questions, because its keystore is not working: sets already made still play, and Sync brings none down. The other says this computer took over from another one: the event's sets came with the backup and play as made, and Sync brings your grants down so you can remake sets and top up spares.

## Granted {#granted}

The tile **Kept on this computer** says whether granted questions are sealed here. They are kept in this computer’s app data and open only while you are signed in. They are never in the event folder, on the backup drive, in a room’s package or in the cloud copy. Made sets travel in the event folder, locked.

The tile “Grants” lists the grants you were given, from the Question Editor. Each row says whether it is “Active”, and gives its “Collections”, its “Questions” and its “Release”. A grant can say “Needs a sync”, or that it was updated since your last sync. When a grant is revoked, ends, has its project archived or has its organization’s exports turned off, it is removed at the next check or sync, and its questions are deleted from this computer. Sets already made from it play until the event is closed.

The tile “Quiz formats” lists the formats your organization set in the editor. Make sets follows the format each stage picks, or the organization’s default when a stage picks none. Pick it on [Stages](stages.md#quiz-format). The tile “Checks and syncs” says when the grants were last checked (“Grants last checked”) and when you last synced (“Last sync”). A check runs when the event opens and every hour while online. Each sync counts one download for each grant on the organization’s Tournament access card; a check counts none.

!!! screenshot "director-sets-granted"
    The Granted tab with its grants, quiz formats and the checks and syncs.

If you have no grant, the tab says to ask your organization for a collection in the Question Editor, and then sync.

## Sets {#sets}

The tile “Sets for this event” counts the sets, and holds “Make sets”. Under it, the tile **Sets** lists each stage with its sets, in a table with “Set”, “Plays”, “Matches”, “Made” and “Status”. A stage has one set a round or one set a match, as **Question sets** says in [the stage’s form](stages.md#form). A stage with no matches placed yet makes no sets: it says so and points to the schedule. When there are no grants, the tab points you to “Go to Granted”.

Press a set’s name to see its questions. The preview lists each question’s number, kind, section and points, and says what the set was made from. “Show the text” shows the words of the questions in this preview only, and they are hidden again when the set is reopened.

!!! screenshot "director-sets-sets"
    The Sets tab with a stage's sets, their status, and the preview of one set.

### Make sets {#make}

Press “Make sets” to make the sets of a stage. The window “Make sets” says whether this computer holds granted questions, and lists the “Stages”. Pick a stage to see what it needs: the table “Need and Have” shows, for each section and rule, how many questions the set needs and how many you have. It fits when the grants hold enough. “Allow repeats when the pool is short” lets a question be in two sets, never twice for the same team, and Director says how many repeat and from which sets. The first time, the window also sets the spares for each room. Press “Make sets” to make them, or “Cancel” to change nothing, and “Done” when they are made.

!!! screenshot "director-sets-make"
    The Make sets window with a stage picked and the Need and Have table.

### Remake a set {#remake}

While no match has played from a set, you can make it again from its preview: the button that begins “Remake” and the set’s name puts its questions back in the pool and draws as many fresh, under the quiz format the stage has now. Director asks you to confirm. If a new release changed or removed a question in a set that has not been played, a band says so, and offers to remake it. The set plays as made unless you do. Once a match has started from a set, it never changes.

## Spares {#spares}

Each room keeps a few spare questions for when a question has to be replaced. The tile “Spares per room” lists each room with what is “Left”, what is “Used” and a “Note”. A room’s spares come from granted questions in no set of this event, so no two rooms share one. At 2 left a room tops up by itself. A used spare comes back as its number, kind and status, never its text.

When a room cannot top up by itself, a line says why: it needs a sync, or the pool is used up, or a spare was used that Director could not match to a match. Press the room’s top-up button to top it up by hand, when that is allowed.

The tile “Spares settings” has “Allow repeats for spares”. It is off by default. When the pool is used up, a room then tops up from sets already played, never with a question that a team in its next matches has played.

!!! screenshot "director-sets-spares"
    The Spares tab with each room's spares left and used.

## Keys {#keys}

- ++left++ and ++right++ move between the tabs, and ++home++ and ++end++ go to the first and last.
- ++tab++ moves between the buttons and the sets, and ++enter++ opens a set.
- ++esc++ closes a window and changes nothing.
- ++ctrl+k++ finds any command by name.

## After Close {#after-close}

Closing the event removes the questions of every set, on this computer and in the rooms. If you reopen the event, a set reads “questions removed at Close”, and a band says “The questions of the sets were removed at Close.” The band has a button that remakes the sets no match has begun. Make them again before you send them: a package leaves such a set out and says so.

## See also {#see-also}

- [Stages](stages.md)
- [Schedule](schedule.md)
- [Rooms](rooms.md)
- [Event setup](setup.md)
