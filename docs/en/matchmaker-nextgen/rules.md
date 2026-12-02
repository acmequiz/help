# Rules and the rule builder

Rules say how a match is played: how many teams and quizzers, how long it runs, what each question is worth, and what a foul costs. This page shows how to read the rules in the rule builder and how to look one up in the middle of a match.

## What you can do here {#what}

- Open any rules from **Settings** and read every field, in the rule builder.
- Change your own rules between matches, and save them.
- Make rules of your own from official rules or an organization's rules, with **Edit a copy**.
- Run **Error Check** to see what is wrong, or worth a look, before a match.
- Look up a rule during a match, without leaving the board.

To choose, copy, import or download rules, see [Settings, Rules](settings.md#rules).

## The rule builder {#builder}

The rule builder opens in the Settings window. Open it from the **Rules** tab: pick a row and press Edit for your own rules, or View for any other rules. Press **← Rules** to go back to the list.

![The rule builder on a copy of the rules, area 1, with the areas list on the left, the Error Check button under it, and the Save bar at the bottom.](../assets/en/rules-builder-teams.png)

At the top you see the name of the rules, a pill that says whose they are (**Your own**, **Official** or **From an organization**), the version, and the buttons **History** and **Push…**.

### Whose rules these are {#whose}

- **Your own** rules can be changed. Their fields are open between matches.
- **Official** rules and rules **From an organization** show every field, and none can be changed. Press **Edit a copy** to make rules of your own from them. The copy opens in the rule builder right away.
- While a match is running, every field is closed and the window says **Locked during a match**. Close the match, or wait for the next one, to change the rules.

### The areas {#areas}

The areas are in a list on the left, in the order a rule is defined: an area uses only what the areas before it define. Press an area to open it.

1. **Teams and seats**: how many teams and quizzers a match has, who scores (**Scoring applies to**), whether teams have captains, and how the seats are laid out.
2. **Match length**: the match duration (**Periods** or **Questions**), overtime, how a match may end, and where it starts.
3. **Time-outs and breaks**: **Teams have time-outs**, the intermission, and substitutions.
4. **Jump period**: the **Jump clock**, the **Prejump clock** and the **Answer clock**, and how a jump is judged when several quizzers jump together.
5. **Fouls**: up to 10 kinds of foul, each with what it costs the quizzer and the team. Press **New foul** to add one.
6. **Appeals and challenges**: up to 10 kinds of appeal, and the limits on them. Press **New appeal type** to add one.
7. **Question types**: each type has its own tab, with points, deductions, bonuses, quiz-outs and clocks. Press **New type** to add one.
8. **Scoring**: every point cell of the rules in one table. A change here is the same change on the type, foul and appeal pages.
9. **Placement and ranking**: how a match is placed, and the optional order Director uses to rank teams across a tournament.
10. **Animations**: which of the seven animations are on. Classic shows none.

An area that is not ready yet is marked **Later**.

### Numbers and equations {#equations}

A point cell shows a number, or the word equation when it holds one. Press the cell to open the equation editor.

![The equation editor open on a point cell, with the Number or equation box, the Variables and Functions headings, and Try it.](../assets/en/rules-equation-editor.png)

- Type a number, or an equation, in **Number or equation**. Under it the editor says whether the equation works. **In words** says what it does, and a problem is marked where it is.
- **Variables** and **Functions** list what an equation may use. Press one to add it to what you typed.
- **Try it** shows the answer for values you can change. **During the match** shows the answer for what a match will have, and Try it uses the first choice.
- Press **Done** to keep the equation. A cell whose equation has a problem turns red. Press **Cancel**, or ++esc++, to drop what you typed.

On official rules and organization rules, the editor is read only.

### Error Check {#check}

Press **Error Check** under the areas list to see everything that is wrong, or worth a look, grouped by area.

- A **Problem** stops a match from starting. The area in the list shows how many it has.
- **Worth a look** does not stop anything.
- Press **Go to** on a line to open the field. When a line needs a name that does not exist yet, **Define it** opens the area where it is defined, with a new one ready to name.
- With nothing found, the window says the rules are ready to play.

### Save and leave {#save}

Nothing is saved until you press **Save**. While there are changes, the bar at the bottom says **Unsaved changes** and offers **Save** and **Discard changes**. Save checks the rules first: if a Problem is found, nothing is saved, and the window says to fix the Problems first.

If you press **← Rules**, or close Settings, with changes you have not saved, the window asks **You have unsaved changes** and offers **Save and leave**, **Leave without saving** and **Keep editing**.

If someone changed the same rules on this laptop since you opened them, Save says so. Go back to the list and open the rules again.

### History and Push {#push}

**History** lists the versions of these rules in the rules library. Press **Open** on a version to read it. A match that was already played keeps the version it started with.

**Push…** sends the saved rules to the library, with a note on what changed. Pushing needs an ACME account that belongs to ACME or to an admin of an organization. Without one, you can still **Export** the rules from the Rules tab and send the file to an admin. Save your changes first: Push sends the saved rules.

## Look up a rule {#lookup}

During a match, a quizmaster can look up a rule in the plain words of the rules in force, without leaving the board. The window is read only, and the match keeps running behind it.

![The Look up a rule window over the board, with the areas list on the left, the word time-out in the search box and the two areas that mention it.](../assets/en/rules-lookup.png)

Open it in either of these ways:

- Press ++ctrl+k++, type **Look up a rule** and press ++enter++.
- Right-click the question number on the board, or press ++tab++ to it and then ++shift+f10++, and pick **Rule lookup...**. The **Tools** menu has the same entry.

The window takes the focus, so you can type at once.

- Type in **Search the rules**. The window shows how many it found. Press the x at the right end of the box (**Clear search**) to start again.
- Press an area in the **Areas** list to read one area, or **All** to read every area.
- Under a topic that counts something, such as time-outs or fouls, a line says how many each team has had so far in this match.
- Names inside a sentence, such as a question type or an equation, are the rules' own labels, as their author wrote them.

With no match open, the window reads the rules a new match would start with. When nothing matches, it says so: these rules have no rule for it, so the official decides. Try a shorter word.

To change a rule, go to **Settings**, then **Rules**, between matches. Press ++esc++ or **Close** to close the lookup.
