import customtkinter as ctk

from solver import solve_kmap


class KMapGUI:

    def __init__(self, parent):

        self.parent = parent

        self.main_frame = ctk.CTkScrollableFrame(
            parent,
            width=900,
            height=700
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # -------------------------
        # TITLE
        # -------------------------

        self.title = ctk.CTkLabel(
            self.main_frame,
            text="K-MAP SOLVER",
            font=("Arial", 28, "bold")
        )

        self.title.pack(pady=20)

        # -------------------------
        # VARIABLES
        # -------------------------

        self.variable_label = ctk.CTkLabel(
            self.main_frame,
            text="Select Number of Variables",
            font=("Arial", 16)
        )

        self.variable_label.pack(
            pady=(10, 5)
        )

        self.variable_menu = ctk.CTkOptionMenu(
            self.main_frame,
            values=[
                "2 Variables",
                "3 Variables",
                "4 Variables"
            ],
            command=self.variable_changed
        )

        self.variable_menu.pack(
            pady=10
        )

        self.variable_menu.set(
            "4 Variables"
        )

        # -------------------------
        # MINTERMS
        # -------------------------

        self.minterm_label = ctk.CTkLabel(
            self.main_frame,
            text="Enter Minterms",
            font=("Arial", 16)
        )

        self.minterm_label.pack(
            pady=(20, 5)
        )

        self.minterm_entry = ctk.CTkEntry(
            self.main_frame,
            width=550,
            placeholder_text="Example: 0,1,2,5,7"
        )

        self.minterm_entry.pack(
            pady=10
        )

        # -------------------------
        # DON'T CARES
        # -------------------------

        self.dontcare_label = ctk.CTkLabel(
            self.main_frame,
            text="Don't-Care Terms (Optional)",
            font=("Arial", 16)
        )

        self.dontcare_label.pack(
            pady=(15, 5)
        )

        self.dontcare_entry = ctk.CTkEntry(
            self.main_frame,
            width=550,
            placeholder_text="Example: 3,6"
        )

        self.dontcare_entry.pack(
            pady=10
        )

        # -------------------------
        # GENERATE BUTTON
        # -------------------------

        self.generate_button = ctk.CTkButton(
            self.main_frame,
            text="Generate K-Map",
            width=220,
            height=45,
            command=self.generate_kmap
        )

        self.generate_button.pack(
            pady=25
        )

        # -------------------------
        # STATUS
        # -------------------------

        self.result_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=("Arial", 17)
        )

        self.result_label.pack(
            pady=10
        )

        # -------------------------
        # K-MAP TITLE
        # -------------------------

        self.kmap_title = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=("Arial", 22, "bold")
        )

        self.kmap_title.pack(
            pady=10
        )

        # -------------------------
        # K-MAP FRAME
        # -------------------------

        self.kmap_frame = ctk.CTkFrame(
            self.main_frame
        )

        # -------------------------
        # SOLVE BUTTON
        # -------------------------

        self.solve_button = ctk.CTkButton(
            self.main_frame,
            text="Solve K-Map",
            width=220,
            height=45,
            command=self.solve_kmap
        )

        # -------------------------
        # SOLUTION
        # -------------------------

        self.solution_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=("Arial", 19, "bold"),
            justify="left"
        )

        self.solution_label.pack(
            pady=20
        )

        # -------------------------
        # GROUPS
        # -------------------------

        self.groups_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            justify="left",
            anchor="w",
            font=("Arial", 16)
        )

        self.groups_label.pack(
            pady=10,
            fill="x",
            padx=20
        )

        # -------------------------
        # STEPS
        # -------------------------

        self.steps_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            justify="left",
            anchor="w",
            font=("Arial", 15)
        )

        self.steps_label.pack(
            pady=20,
            fill="x",
            padx=20
        )

    # ==================================================
    # VARIABLE CHANGE
    # ==================================================

    def variable_changed(self, choice):

        self.result_label.configure(
            text=""
        )

        self.kmap_title.configure(
            text=""
        )

        self.solution_label.configure(
            text=""
        )

        self.groups_label.configure(
            text=""
        )

        self.steps_label.configure(
            text=""
        )

        for widget in (
            self.kmap_frame.winfo_children()
        ):
            widget.destroy()

        self.kmap_frame.pack_forget()
        self.solve_button.pack_forget()

    # ==================================================
    # PARSE TERMS
    # ==================================================

    def parse_terms(self, text):

        if not text.strip():
            return []

        try:

            values = [
                int(x.strip())
                for x in text.split(",")
                if x.strip()
            ]

            # Remove duplicates
            return sorted(set(values))

        except ValueError:

            return None

    # ==================================================
    # GENERATE K-MAP
    # ==================================================

    def generate_kmap(self):

        minterms = self.parse_terms(
            self.minterm_entry.get()
        )

        dont_cares = self.parse_terms(
            self.dontcare_entry.get()
        )

        # Invalid text
        if (
            minterms is None
            or dont_cares is None
        ):

            self.result_label.configure(
                text=(
                    "Error: Enter valid numbers "
                    "separated by commas."
                )
            )

            return

        # Number of variables
        variable_text = (
            self.variable_menu.get()
        )

        if variable_text == "2 Variables":

            variables = 2

        elif variable_text == "3 Variables":

            variables = 3

        else:

            variables = 4

        # Maximum allowed minterm
        max_minterm = (
            2 ** variables
        ) - 1

        # Validate minterms
        if any(
            x < 0 or x > max_minterm
            for x in minterms
        ):

            self.result_label.configure(
                text=(
                    f"Error: Minterms must be "
                    f"between 0 and {max_minterm}."
                )
            )

            return

        # Validate don't-cares
        if any(
            x < 0 or x > max_minterm
            for x in dont_cares
        ):

            self.result_label.configure(
                text=(
                    f"Error: Don't-care terms must "
                    f"be between 0 and {max_minterm}."
                )
            )

            return

        # Overlap check
        if set(minterms) & set(dont_cares):

            self.result_label.configure(
                text=(
                    "Error: A term cannot be both "
                    "a minterm and a don't-care."
                )
            )

            return

        # Generate K-Map
        self.create_kmap(
            variables,
            minterms,
            dont_cares
        )

        self.result_label.configure(
            text=(
                f"K-Map generated successfully "
                f"for {variables} variables."
            )
        )

        self.kmap_title.configure(
            text="K-MAP"
        )

        self.solution_label.configure(
            text=""
        )

        self.groups_label.configure(
            text=""
        )

        self.steps_label.configure(
            text=""
        )

        self.solve_button.pack(
            pady=25
        )

    # ==================================================
    # CREATE K-MAP
    # ==================================================

    def create_kmap(
        self,
        variables,
        minterms,
        dont_cares
    ):

        for widget in (
            self.kmap_frame.winfo_children()
        ):
            widget.destroy()

        self.kmap_frame.pack(
            pady=15,
            padx=10
        )

        # Store cells
        self.kmap_cells = {}

        # -------------------------
        # GRAY CODE
        # -------------------------

        if variables == 2:

            rows = [0, 1]
            columns = [0, 1]

            row_labels = [
                "A=0",
                "A=1"
            ]

            column_labels = [
                "B=0",
                "B=1"
            ]

        elif variables == 3:

            rows = [0, 1]
            columns = [0, 1, 3, 2]

            row_labels = [
                "A=0",
                "A=1"
            ]

            column_labels = [
                "BC=00",
                "01",
                "11",
                "10"
            ]

        else:

            rows = [0, 1, 3, 2]
            columns = [0, 1, 3, 2]

            row_labels = [
                "AB=00",
                "01",
                "11",
                "10"
            ]

            column_labels = [
                "CD=00",
                "01",
                "11",
                "10"
            ]

        # -------------------------
        # CORNER
        # -------------------------

        corner = ctk.CTkLabel(
            self.kmap_frame,
            text="",
            width=100,
            height=40
        )

        corner.grid(
            row=0,
            column=0,
            padx=3,
            pady=3
        )

        # -------------------------
        # COLUMN HEADERS
        # -------------------------

        for col, label in enumerate(
            column_labels
        ):

            header = ctk.CTkLabel(
                self.kmap_frame,
                text=label,
                width=100,
                height=40,
                font=("Arial", 14, "bold")
            )

            header.grid(
                row=0,
                column=col + 1,
                padx=3,
                pady=3
            )

        # -------------------------
        # CELLS
        # -------------------------

        for row_index, row_value in enumerate(
            rows
        ):

            row_label = ctk.CTkLabel(
                self.kmap_frame,
                text=row_labels[row_index],
                width=100,
                height=60,
                font=("Arial", 14, "bold")
            )

            row_label.grid(
                row=row_index + 1,
                column=0,
                padx=3,
                pady=3
            )

            for col_index, col_value in enumerate(
                columns
            ):

                if variables == 2:

                    minterm = (
                        (row_value << 1)
                        | col_value
                    )

                else:

                    minterm = (
                        (row_value << 2)
                        | col_value
                    )

                # Cell value
                if minterm in minterms:

                    value = "1"

                elif minterm in dont_cares:

                    value = "X"

                else:

                    value = "0"

                cell = ctk.CTkLabel(
                    self.kmap_frame,
                    text=f"{value}\n({minterm})",
                    width=100,
                    height=65,
                    fg_color=(
                        "gray75",
                        "gray25"
                    ),
                    corner_radius=5,
                    font=("Arial", 16, "bold")
                )

                cell.grid(
                    row=row_index + 1,
                    column=col_index + 1,
                    padx=3,
                    pady=3
                )

                self.kmap_cells[minterm] = cell

    # ==================================================
    # SOLVE K-MAP
    # ==================================================

    def solve_kmap(self):

        minterms = self.parse_terms(
            self.minterm_entry.get()
        )

        dont_cares = self.parse_terms(
            self.dontcare_entry.get()
        )

        variable_text = (
            self.variable_menu.get()
        )

        if variable_text == "2 Variables":

            variables = 2

        elif variable_text == "3 Variables":

            variables = 3

        else:

            variables = 4

        if (
            minterms is None
            or dont_cares is None
        ):

            self.solution_label.configure(
                text="Invalid input."
            )

            return

        # Solve
        expression, groups = solve_kmap(
            minterms,
            dont_cares,
            variables
        )

        # Show expression
        self.solution_label.configure(
            text=(
                "Simplified Expression:\n\n"
                f"{expression}"
            )
        )

        # Reset cell colors
        for cell in self.kmap_cells.values():

            cell.configure(
                fg_color=(
                    "gray75",
                    "gray25"
                )
            )

        # Highlight solved groups
        for group in groups:

            for minterm in group[
                "covered_minterms"
            ]:

                if minterm in self.kmap_cells:

                    self.kmap_cells[
                        minterm
                    ].configure(
                        fg_color=(
                            "lightblue",
                            "darkblue"
                        )
                    )

        # -------------------------
        # GROUP INFORMATION
        # -------------------------

        if not groups:

            self.groups_label.configure(
                text="No groups required."
            )

            self.steps_label.configure(
                text=""
            )

            return

        group_text = (
            "Groups Found:\n\n"
        )

        for i, group in enumerate(
            groups,
            start=1
        ):

            covered_text = ", ".join(
                str(x)
                for x in group[
                    "covered_minterms"
                ]
            )

            group_text += (
                f"Group {i}:\n"
                f"  Term: "
                f"{group['expression']}\n"
                f"  Covered Minterms: "
                f"{covered_text}\n\n"
            )

        self.groups_label.configure(
            text=group_text
        )

        # -------------------------
        # SOLUTION STEPS
        # -------------------------

        steps = (
            "Solution Steps:\n\n"
        )

        steps += (
            "1. Identify the required "
            "minterms.\n"
            f"   Minterms = "
            f"{', '.join(map(str, minterms))}\n\n"
        )

        if dont_cares:

            steps += (
                "2. Use the don't-care terms "
                "where beneficial.\n"
                f"   Don't-Cares = "
                f"{', '.join(map(str, dont_cares))}\n\n"
            )

        else:

            steps += (
                "2. No don't-care terms "
                "were specified.\n\n"
            )

        steps += (
            "3. Form the largest possible "
            "valid groups.\n\n"
        )

        for i, group in enumerate(
            groups,
            start=1
        ):

            covered_text = ", ".join(
                str(x)
                for x in group[
                    "covered_minterms"
                ]
            )

            steps += (
                f"Group {i}: "
                f"{covered_text}\n"
                f"   → "
                f"{group['expression']}\n\n"
            )

        steps += (
            "4. Combine the simplified "
            "terms.\n\n"
            f"Final Answer: {expression}"
        )

        self.steps_label.configure(
            text=steps
        )