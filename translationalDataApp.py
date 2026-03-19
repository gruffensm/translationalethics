import tkinter as tk
from tkinter import ttk, scrolledtext
import tkinter.font as tkFont

##Edit stories when written!!

SCENARIOS = {
    "Research" : {
        "subtitle": "Explore the ethical implications of researching the affects of AI",
   "fields": [
        ("month",               "Month of the Year",            "noun",      "e.g. January"),
        ("university",          "Name of a University",         "noun",      "e.g. MIT"),
        ("website",           "Website",           "noun",      "e.g. Reddit"),
        ("effect", "What Part of Users did the System Effect", "noun", "e.g. thoughts"),
        ("ai_adjective",        "Describes the AI Responses",   "adjective", "e.g. persuasive"),
        ("traumatic_experience","A Difficult Life Experience",  "noun",      "e.g. bereavement"),
        ("identity_group",      "A Demographic Group",          "noun",      "e.g. a veteran"),
        ("time_period",         "A Length of Time",             "noun",      "e.g. six months"),
        ("consent_noun",        "Ethical Research Requirement", "noun",      "e.g. informed consent"),
        ("tech_adjective",      "Describes the Technology",     "adjective", "e.g. manipulative"),
        ("transparency_noun",   "A Good Quality",          "noun",      "e.g. transparency"),
        ("appropriation_noun",  "A Bad Thing to Do",   "noun",      "e.g. appropriation"),
        ("harm_verb",           "What Happens to Sensitive Issues", "verb",  "e.g. trivialising"),
        ("institution_type",    "Type of Organisation",         "noun",      "e.g. universities"),
        ("harmful_adjective",   "Describes Harmful Practices",  "adjective", "e.g. deceptive"),
    ],
    "story": """\

In {month} 2025, reports revealed that researchers at the {university} had \
conducted an experiment on {website} using AI-generated accounts \
to take part in discussions and influence {effect}. The users interacting \
with these accounts were not aware that they were part of a study, and the AI systems \
were designed to produce {ai_adjective}, human-like responses. In some cases, the bots \
explicitly presented themselves as individuals with particular lived experiences, for \
example as a survivor of {traumatic_experience} or as {identity_group}. \
The experiment ran for {time_period} before the \
moderators were informed, despite {website} having clear rules against \
AI-generated content.\

This situation raised serious ethical concerns about how the research was conducted. \
The study involved interacting with participants without their {consent_noun}, and it \
relied on deception, including the misrepresentation of identity and lived experience. \
These choices raise questions about respect for participants, the responsibilities \
researchers have when engaging with online communities, and the extent to which \
{tech_adjective} technologies should be used in real-world settings without \
{transparency_noun}.

There are also a number of potential harms associated with this work. The groups whose \
identities were imitated may be harmed through the {appropriation_noun} and \
misrepresentation of their experiences, potentially {harm_verb} sensitive issues and \
undermining trust in genuine accounts. Members of the wider community may also lose \
trust in {website} and in other users on the platform. More broadly, this kind of \
research risks damaging public confidence in {institution_type} and in AI more \
generally, and could contribute to the normalisation of {harmful_adjective} practices \
in both research and online communication.


\
Discussion Questions: \
Can you think of any more ethical harms this study raises? \
If you were to repeat this study, what would you change? \

"""
},
  "Robotics/Automation": {
    "subtitle": "Explore the ethical implications of automated and personalised systems",
    "fields": [
        ("year",                    "Year of Study",                    "noun",      "e.g. second-year"),
        ("subject",                 "Academic Subject",                 "noun",      "e.g. computer science"),
        ("university",              "Name of a University",             "noun",      "e.g. University of Glasgow"),
        ("delivery_noun",           "What the System Did",             "noun",      "e.g. Moved a rail"),
        ("app_noun",                "A Digital Tool",                   "noun",      "e.g. app"),
        ("rec_adjective",           "Describe the Recommendations",    "adjective", "e.g. targeted"),
        ("transparency_adjective",  "Describe Data Openness",          "adjective", "e.g. transparent"),
        ("fairness_noun",           "An Ethical Principle",             "noun",      "e.g. fairness"),
        ("characteristic1",         "A Physical Characteristic",        "noun",      "e.g. body shape"),
        ("characteristic2",         "A Behavioural Characteristic",     "noun",      "e.g. spending habits"),
        ("automation_noun",         "A Type of Automation",             "noun",      "e.g. robotics"),
        ("justification_noun",      "A Reason Why Users Would Want This",    "noun",      "e.g. justification"),
        ("bias",          "Societal Quality",     "noun",      "e.g. body image"),
        ("bias_adjective",          "Describes Unfair Suggestions",     "adjective", "e.g. biased"),
        ("exclusion_noun",          "Negative Consequence",         "noun",      "e.g. exclusion"),
        ("job_noun",                "Employment Consequence",           "noun",      "e.g. job losses"),
        ("consumption_noun",        "User Behaviour",                 "noun",      "e.g. overconsumption"),
    ],
   
 "story": """\

A {year} undergraduate {subject} group project at the {university} involved students \
designing a system which {delivery_noun}. It also used a {app_noun} to use user data to \
improve the system.\

This system raises a number of ethical concerns about how it is designed and used. \
One concern is whether collecting and using personal data in this way is \
{transparency_adjective}, and whether users meaningfully understand or consent to how \
their data shapes recommendations. There are also questions about {fairness_noun}, \
including whether the system treats users differently based on characteristics such as \
{characteristic1} or {characteristic2}. In addition, this use of {automation_noun} \
raises concerns about necessity and responsibility, particularly if it replaces human \
roles without clear {justification_noun}.

These ethical concerns may also lead to a range of harms. Recommendations influenced \
by {characteristic1} or past behaviour could reinforce {bias}. Some customers \
may receive limited or {bias_adjective} suggestions, leading to {exclusion_noun}.  
The increased reliance on {automation_noun} could contribute \
to {job_noun}. Users may also not be aware of how they are affected by the system.\



\
Discussion Questions: \
Can you think of any more ethical harms this study raises?\
If you were to repeat this study, what would you change?\
"""
}

    
}

#GUI Interface

class MadLibsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Decisions and Dangers")
        self.configure(bg="#EEF2F7")
        self.minsize(700, 600)
        self.resizable(True, True)

        self._build_header()
        self._build_tabs()
        self._build_main_area()
        self._build_instructions()

        # Load first scenario
        self.scenario_names = list(SCENARIOS.keys())
        self._load_scenario(self.scenario_names[0])

    # ── Header ────────────────────────────────────────────────────────────────

    def _build_header(self):
        hf = tk.Frame(self, bg="#EEF2F7")
        hf.pack(fill="x", pady=(32, 8))

        tk.Label(hf, text="Decisions and Dangers",
                 font=("Helvetica", 26, "bold"),
                 bg="#EEF2F7", fg="#1A1A2E").pack()
        tk.Label(hf, text="Explore ethical dilemmas in AI system design through interactive scenarios",
                 font=("Helvetica", 11),
                 bg="#EEF2F7", fg="#8893A4").pack(pady=(4, 0))

    # ── Tabs ──────────────────────────────────────────────────────────────────

    def _build_tabs(self):
        tf = tk.Frame(self, bg="#FFFFFF", bd=0, highlightthickness=0)
        tf.pack(fill="x", padx=40, pady=(16, 0))

        # rounded-ish tab bar container
        bar = tk.Frame(tf, bg="#FFFFFF", pady=5, padx=5)
        bar.pack(fill="x")

        self.tab_buttons = {}
        self.active_tab = tk.StringVar()

        for name in SCENARIOS:
            btn = tk.Button(
                bar, text=name,
                font=("Helvetica", 10, "bold"),
                bd=0, padx=16, pady=8,
                cursor="hand2",
                relief="flat",
                command=lambda n=name: self._load_scenario(n)
            )
            btn.pack(side="left", padx=3)
            self.tab_buttons[name] = btn

    def _set_active_tab(self, name):
        for n, btn in self.tab_buttons.items():
            if n == name:
                btn.configure(bg="#1A1A2E", fg="#FFFFFF")
            else:
                btn.configure(bg="#F4F7FB", fg="#8893A4")

    # ── Main card area ────────────────────────────────────────────────────────

    def _build_main_area(self):
        outer = tk.Frame(self, bg="#EEF2F7")
        outer.pack(fill="both", expand=True, padx=40, pady=12)

        self.card = tk.Frame(outer, bg="#FFFFFF", bd=0,
                             highlightbackground="#DDE3EC",
                             highlightthickness=1)
        self.card.pack(fill="both", expand=True)

        # Scenario title + subtitle
        self.lbl_title = tk.Label(self.card, text="",
                                  font=("Helvetica", 15, "bold"),
                                  bg="#FFFFFF", fg="#1A1A2E", anchor="w")
        self.lbl_title.grid(row=0, column=0, columnspan=4,
                            sticky="w", padx=24, pady=(20, 0))

        self.lbl_sub = tk.Label(self.card, text="",
                                font=("Helvetica", 10),
                                bg="#FFFFFF", fg="#8893A4", anchor="w")
        self.lbl_sub.grid(row=1, column=0, columnspan=4,
                          sticky="w", padx=24, pady=(2, 16))

        # Fields will be inserted dynamically
        self.field_frame = tk.Frame(self.card, bg="#FFFFFF")
        self.field_frame.grid(row=2, column=0, columnspan=4,
                              sticky="nsew", padx=24)
        self.card.columnconfigure(0, weight=1)
        self.card.columnconfigure(2, weight=1)

        # Action buttons
        btn_row = tk.Frame(self.card, bg="#FFFFFF")
        btn_row.grid(row=3, column=0, columnspan=4,
                     sticky="e", padx=24, pady=16)

        tk.Button(btn_row, text="↺  Reset",
                  font=("Helvetica", 10),
                  bg="#FFFFFF", fg="#1A1A2E",
                  relief="solid", bd=1,
                  padx=14, pady=6, cursor="hand2",
                  command=self._reset).pack(side="left", padx=(0, 8))

        tk.Button(btn_row, text="Generate Scenario →",
                  font=("Helvetica", 10, "bold"),
                  bg="#1A1A2E", fg="#FFFFFF",
                  relief="flat", bd=0,
                  padx=18, pady=8, cursor="hand2",
                  command=self._generate).pack(side="left")

    # ── Instructions ──────────────────────────────────────────────────────────

    def _build_instructions(self):
        f = tk.Frame(self, bg="#EEF2F7")
        f.pack(fill="x", padx=40, pady=(0, 32))

        tk.Label(f, text="How to Use",
                 font=("Helvetica", 13, "bold"),
                 bg="#EEF2F7", fg="#1A1A2E", anchor="w").pack(anchor="w")

        steps = [
            "Choose an ethical scenario from the tabs above",
            "Fill in all the blanks with words matching the type indicated",
            'Click "Generate Scenario" to see your AI ethics case study',
            "Discuss the questions and ethical considerations with your group",
            "Try different scenarios to explore various ethical challenges",
        ]
        for i, step in enumerate(steps, 1):
            tk.Label(f, text=f"{i}.  {step}",
                     font=("Helvetica", 10),
                     bg="#EEF2F7", fg="#555E6E", anchor="w").pack(anchor="w", pady=2)

    # ── Dynamic field loading ─────────────────────────────────────────────────

    def _load_scenario(self, name):
        self.current_scenario = name
        scenario = SCENARIOS[name]

        self._set_active_tab(name)
        self.lbl_title.configure(text=f"{name} Scenario")
        self.lbl_sub.configure(text=scenario["subtitle"])

        # Clear old fields
        for widget in self.field_frame.winfo_children():
            widget.destroy()
        self.entries = {}

        fields = scenario["fields"]
        for i, (key, label, part, placeholder) in enumerate(fields):
            row, col = divmod(i, 2)
            col_offset = col * 2

            # Label
            lf = tk.Frame(self.field_frame, bg="#FFFFFF")
            lf.grid(row=row * 2, column=col_offset, sticky="w",
                    pady=(10, 2), padx=(0, 20))
            tk.Label(lf, text=label,
                     font=("Helvetica", 10, "bold"),
                     bg="#FFFFFF", fg="#1A1A2E").pack(side="left")
            tk.Label(lf, text=f" ({part})",
                     font=("Helvetica", 10, "italic"),
                     bg="#FFFFFF", fg="#C9956C").pack(side="left")

            # Entry
            var = tk.StringVar()
            entry = tk.Entry(self.field_frame, textvariable=var,
                             font=("Helvetica", 10),
                             bg="#F4F7FB", fg="#1A1A2E",
                             relief="solid", bd=1,
                             width=28, insertbackground="#1A1A2E")
            entry.grid(row=row * 2 + 1, column=col_offset, sticky="ew",
                       padx=(0, 20), pady=(0, 4))

            # Placeholder logic
            entry.insert(0, placeholder)
            entry.configure(fg="#BCC5D1")

            def on_focus_in(e, en=entry, ph=placeholder):
                if en.get() == ph:
                    en.delete(0, "end")
                    en.configure(fg="#1A1A2E")

            def on_focus_out(e, en=entry, ph=placeholder):
                if not en.get():
                    en.insert(0, ph)
                    en.configure(fg="#BCC5D1")

            entry.bind("<FocusIn>", on_focus_in)
            entry.bind("<FocusOut>", on_focus_out)

            self.entries[key] = (entry, placeholder)

        self.field_frame.columnconfigure(0, weight=1)
        self.field_frame.columnconfigure(2, weight=1)

    # ── Generate ──────────────────────────────────────────────────────────────

    def _generate(self):
        scenario = SCENARIOS[self.current_scenario]
        words = {}
        missing = []

        for key, (entry, placeholder) in self.entries.items():
            val = entry.get().strip()
            if not val or val == placeholder:
                missing.append(key)
            else:
                words[key] = val

        if missing:
            self._show_story(
                f"Please fill in all fields before generating.\n\nMissing: {', '.join(missing)}"
            )
            return

        story = scenario["story"].format(**words)
        self._show_story(story)

    def _show_story(self, text):
        win = tk.Toplevel(self)
        win.title("Your AI Ethics Scenario")
        win.configure(bg="#1A1A2E")
        win.minsize(560, 400)

        tk.Label(win, text="Your Scenario",
                 font=("Helvetica", 16, "bold"),
                 bg="#1A1A2E", fg="#EEF2F7").pack(pady=(24, 8))

        box = scrolledtext.ScrolledText(
            win, font=("Helvetica", 11),
            bg="#242444", fg="#EEF2F7",
            relief="flat", bd=0,
            padx=20, pady=16,
            wrap="word", width=60, height=20
        )
        box.pack(fill="both", expand=True, padx=24, pady=(0, 8))
        box.insert("1.0", text)
        box.configure(state="disabled")

        tk.Button(win, text="Close",
                  font=("Helvetica", 10),
                  bg="#E63946", fg="#FFFFFF",
                  relief="flat", padx=16, pady=8,
                  cursor="hand2",
                  command=win.destroy).pack(pady=(0, 20))

    # ── Reset ─────────────────────────────────────────────────────────────────

    def _reset(self):
        for key, (entry, placeholder) in self.entries.items():
            entry.delete(0, "end")
            entry.insert(0, placeholder)
            entry.configure(fg="#BCC5D1")


# ── Run ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = MadLibsApp()
    app.mainloop()
    

run()
