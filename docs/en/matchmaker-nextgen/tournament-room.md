# Tournament room

A tournament room is this laptop's place in a tournament run from the head table. You join once, and say which room this laptop is. The head table then sends the matches, the rules and the questions, and takes the results back. This page covers joining, the link to the head table, leaving a room, and what to do when the saved room is damaged.

## What you can do here {#what}

- Join the event with the address and the code the head table shows.
- Say which room this laptop is.
- See whether this laptop is connected to the head table.
- Leave the room, so this laptop forgets the event.
- Clear a damaged saved room and join again.
- Follow the steps of a match from the Steps view.

## Open it {#open}

Press **Settings** at the bottom of the board, then **Tournament room** in the list on the left, under Matches. Ctrl+K also finds it. The panel is called **Join the event**.

![The Join the event panel with the head table address filled in and the Event Code field empty, before joining.](../assets/en/room-join.png)

## Join the event {#join}

The head table shows an address and an Event Code. The laptop does not look around the network for it: you type both.

1. Type the **Head table address**, for example 192.168.1.20.
2. Type the **Event Code**.
3. Press **Join**. The button says **Joining...** while it works.

The Event Code is not shown again after you join. The field says **Saved for this run**; to join a second time, type the code again.

If the join does not work, a line under the button says why:

- **Enter the address as four numbers, such as 192.168.1.20.** Fix the address.
- **Nothing answered at that address. Check the address and that this laptop is on the head table’s network.** Check the address, and that the laptop is on the same network as the head table.
- **The hub did not accept the join.** Check the code and try again.
- **Another computer is answering as the hub for this event. Tell the director.** Nothing was taken from that computer. If the director says that computer is the hub now, press **Join this hub**. The laptop asks first, and says that the Event Code goes to that computer. Press **Send the code and show the check**, then **The check matches, join this hub** only when the check shown is the same as the one on the director's screen. **Cancel** stops at either step.

## When the head table is busy with another event {#other-event}

If the director leaves your event, for example to open another one, or another computer answers at the head table's address, the room says so, for example “The director left this event.”, and sends nothing to that computer. It keeps trying and joins again by itself when your event is open again, as long as the app stays open. If the Event Code was changed, join again with the new code. Join the computer that answers now only if the director tells you to.

## Pick this laptop's room {#pick}

After a join the panel says which event you joined, with the event's name in a line such as "Joined Saturday Open.", and lists the rooms under **Pick this laptop’s room**. Press the room this laptop is.

![The panel after joining, with the event's name and the three rooms to pick from.](../assets/en/room-joined.png)

A room another computer holds says **Held by another computer**. Pressing it asks first: moving a room here asks the head table to move it. Press **Move it here** to ask, or **Cancel**. The panel then says that it asked the head table, and the head table answers in a moment.

Once you have a room the panel says This laptop is and the room's name.

## The link to the head table {#link}

A line under the join button says where the link stands:

- **Not joined yet.** before you join.
- **Connected to the head table**, with Wi-Fi or Ethernet in brackets, when the link works.
- **Not connected. The room keeps going and tries again by itself.** when the link is down. Matches and results all keep working, and the results go to the head table when the link is back.

Below it, the line that starts with Last reached the head table says how long ago the head table last answered, or **The head table has not answered yet.**

![The panel in a room, connected to the head table, with the ways to reach the head table and the Leave this room button.](../assets/en/room-linked.png)

**Ways to reach the head table** lists what this laptop can use: **Wi-Fi**, **Ethernet**, **Flash drive**, and **QuizNet**, which comes in a later update.

## Join again after the questions were removed {#join-again}

A room removes its questions when the event is closed, or seven days after its last match. When it hears that the event is open again, the **Steps** view shows **Join again**. Press it, and the laptop leaves the room, joins the same head table with the same address and code, and asks for the same room. You type nothing. The director must press Allow, and then the questions come by themselves; after a close, the director makes the question sets again and sends them.

Ctrl+K has it too, as “Join again after the questions were removed”. The button is off, and says why, while a match is open, while something waits to send, when the head table is not connected, or when this laptop holds no room.

When the questions were removed on a drive, open **Settings › Tournament room**, press **Leave this room** and join the event again.

If the laptop left the room but could not join again, the address is filled in. Type the Event Code and press **Join**. If it says that another computer answers at the address, ask the head table first.

## Leave this room {#leave}

Leave the room when this laptop is done with the event, or when the saved room is damaged.

1. Press **Leave this room**. The button shows while this laptop is in a room.
2. The laptop asks first. It says that it drops its link to the head table and forgets the event and its room, and that the next time it asks which room. It also says what is lost: any match results the head table has not confirmed yet, any other messages for the head table, and an open call for help.
3. Press **Leave this room** again to go on, or **Stay in the room** to change nothing.
4. The window says **Leaving...**, and then that this laptop forgot the event.

![The question before leaving, saying what leaving does and what is lost, with Leave this room and Stay in the room.](../assets/en/room-leave.png)

You cannot leave while a match is in play. The button is gray and says **Finish the match first.** Ctrl+K also has **Leave this room**; it asks the same question first, and it too waits for the match to end.

If leaving fails, the window says **This laptop could not leave the room. Try again.** Press it again.

## If the saved room is damaged {#damaged}

If the power goes at the wrong moment, the room's saved state on this laptop can be left unreadable. The panel then says that the saved room on this laptop is damaged and cannot be opened, and to press **Leave this room** to clear it and then join again. Joining does not fix it: a join with the right address gives the same notice, never a problem with the address.

![The panel with the damaged-room notice under the Join button and the Leave this room button.](../assets/en/room-damaged.png)

Your matches are kept. They are stored apart from the saved room, and clearing the room does not touch them.

Press **Leave this room**. The question for a damaged room says that the laptop clears it, drops its link and forgets the event and its room, and that your matches are kept. What is saved in the room for the head table is handled like this:

- Match results the head table had not confirmed are copied to a folder first, so they are not lost. After the leave, the window says how many were copied, to a folder whose name starts with kept-results in the events folder of the app.
- Other messages for the head table are lost. The question says how many.

After the leave, the window says that the laptop cleared the damaged saved room, and that your matches are kept. Join the event again, and pick this laptop's room. See also [After a power cut](power-cut.md).

## The Steps view {#steps}

Once this laptop is in a room, the board's bottom bar shows the room's name and the word steps, for example Room 1 steps, in the place of New match. It opens the Steps view, which follows the room's matches through the day. It is also where you ask the director to allow a match.

![The Steps view for a match: its teams and the six steps, with the button that asks the director to allow it.](../assets/en/room-steps.png)

The view shows one match at a time, with its teams and its six steps, and a list of the room's matches. **Next** and the button that shows the next match, such as Show Match 4, move to another match. A match whose details changed shows a **Changed** tag, and **Got it** clears it.

The six steps of a match are:

1. **Package in** says the head table's package has arrived, and which revision, with every set held shut.
2. One step that changes its title as the match gets closer. It reads Questions open at and the time while the match waits to open by itself; with nothing to type, no question can be seen until then. To play the match sooner, ask the director here; see below. Once the director allowed it, the step reads “Opened by the director”.
3. **Open the match** opens it on the quizmaster's screen, with every quizzer on the bench.
4. **Seat quizzers and choose captains** is done on the quizmaster's screen.
5. **Play the match**
6. **Result to Director** says whether the head table has the result.

To play a match out of order, or when this laptop's clock can't be trusted, press **Ask the director to allow this match**. Director shows the ask in Results, and the director presses Allow. The Allow goes by network, or on the next drive, and the match then opens here by itself. While you wait, the step reads “Waiting for the director to allow this match”. When the Allow comes too late, or this computer was restarted after you asked, ask again.

The list of the room's matches shows the **Match**, **Time**, **Teams** and **Status** of each, and a **Round** column when the event has rounds. A match's status can be **Played**, **Result waiting**, **Result not sent yet**, **In play**, **Open now**, **Unlocked**, “Waiting for the director”, “Ask the director” or **Set not made yet**.

Without a link, the room plays on: matches and results all work, and results go when the link is back.
