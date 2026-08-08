"""
Application Manager.
"""

import difflib
import subprocess
from pathlib import Path

from controllers.desktop.application.application_discovery import (
    ApplicationDiscovery,
)
from repositories.application_repository import ApplicationRepository


class ApplicationManager:
    """
    Manages the automatically discovered application catalog.
    """

    def __init__(
        self,
        llm=None,
    ) -> None:

        self._llm = llm

        self.repository = ApplicationRepository()
        self.discovery = ApplicationDiscovery()

        self.refresh()

    def refresh(self) -> int:
        """
        Refresh the application registry from Windows.

        Returns the number of applications currently discovered.
        """

        applications = self.discovery.discover()

        self.repository.clear()

        for application in applications:
            self.repository.add(application)

        return self.repository.count()

    def resolve(
        self,
        application: str,
    ):
        """
        Resolve an application name.

        Resolution order:

        1. Exact match
        2. Repository partial match
        3. Normalized match
        4. Token match
        5. Fuzzy match
        6. AI semantic resolution

        The AI is only allowed to select from applications
        already discovered by FRIDAY.
        """

        query = application.strip().lower()

        if not query:
            return None

        # --------------------------------------------------
        # 1. Exact / repository resolution
        # --------------------------------------------------

        app = self.repository.get(query)

        if app is not None:
            return app

        applications = self.repository.all()

        if not applications:
            return None

        # --------------------------------------------------
        # 2. Normalized matching
        # --------------------------------------------------

        normalized_query = self._normalize(query)

        normalized_matches = [
            app for app in applications if self._normalize(app.name) == normalized_query
        ]

        if len(normalized_matches) == 1:
            return normalized_matches[0]

        # --------------------------------------------------
        # 3. Token-based matching
        # --------------------------------------------------

        token_matches = [
            app
            for app in applications
            if self._tokens_match(
                normalized_query,
                self._normalize(app.name),
            )
        ]

        if len(token_matches) == 1:
            return token_matches[0]

        # --------------------------------------------------
        # 4. Fuzzy matching
        # --------------------------------------------------

        candidates = []

        for app in applications:

            candidate = self._normalize(app.name)

            ratio = difflib.SequenceMatcher(
                None,
                normalized_query,
                candidate,
            ).ratio()

            if ratio >= 0.65:

                candidates.append(
                    (
                        ratio,
                        app,
                    )
                )

        candidates.sort(
            key=lambda item: item[0],
            reverse=True,
        )

        if candidates:

            best_score = candidates[0][0]

            if len(candidates) > 1:

                second_score = candidates[1][0]

                # Don't guess when two applications
                # have almost identical scores.
                if best_score - second_score >= 0.08:
                    return candidates[0][1]

            else:
                return candidates[0][1]

        # --------------------------------------------------
        # 5. AI semantic resolution
        # --------------------------------------------------

        return self._resolve_with_ai(
            query,
            applications,
        )

    def launch(
        self,
        application: str,
    ) -> bool:
        """
        Launch an application using intelligent
        local + AI resolution.
        """

        app = self.resolve(application)

        if app is None:

            # The application may have been installed
            # since FRIDAY started.

            self.refresh()

            app = self.resolve(application)

        if app is None:
            return False

        executable = Path(app.executable)

        if not executable.exists():

            # Application may have been removed or moved
            # since the last discovery.

            self.refresh()

            app = self.resolve(application)

            if app is None:
                return False

            executable = Path(app.executable)

            if not executable.exists():
                return False

        try:

            subprocess.Popen([str(executable)])

            return True

        except OSError:

            return False

    def _resolve_with_ai(
        self,
        query: str,
        applications,
    ):
        """
        Ask the LLM to identify which discovered
        application the user meant.

        The LLM is given application names only.

        It cannot provide an executable path.
        """

        if self._llm is None:
            return None

        if not applications:
            return None

        names = [application.name for application in applications]

        catalog = "\n".join(f"- {name}" for name in names)

        prompt = f"""
You are FRIDAY's application resolver.

The user wants to open an application.

User's application request:
{query}

These are the ONLY applications currently
discovered by FRIDAY:

{catalog}

Determine which ONE discovered application
the user most likely means.

Examples:

"vsc" -> Visual Studio Code
"vscode" -> Visual Studio Code
"vs code" -> Visual Studio Code
"chrome" -> Google Chrome
"google browser" -> Google Chrome

IMPORTANT:

- Choose ONLY from the provided application list.
- Do NOT invent an application.
- Do NOT provide an executable path.
- Do NOT provide explanations.
- Return exactly one open_application action.
- The application argument MUST be the exact name
  from the provided list.

If no application is a reasonable match,
return an empty actions list.
"""

        try:

            response = self._llm.generate(prompt)

            print("[APPLICATION AI] Response:", response)
            print(
                "[APPLICATION AI] Plan:",
                getattr(response, "plan", None),
            )

        except Exception as exc:

            print(f"[APPLICATION] AI resolution failed: {exc}")

            return None

        if response is None:
            return None

        plan = getattr(
            response,
            "plan",
            None,
        )

        if plan is None:
            return None

        for action in plan.actions:

            if action.skill != "open_application":
                continue

            candidate = action.arguments.get("application")

            if not isinstance(candidate, str):
                continue

            candidate = candidate.strip()

            if not candidate:
                continue

            # --------------------------------------------------
            # CRITICAL SECURITY / SAFETY CHECK
            # --------------------------------------------------
            #
            # Never trust an application name returned
            # by the LLM unless it exists in FRIDAY's
            # discovered registry.
            #

            app = self.repository.get(candidate)

            if app is not None:
                print("[APPLICATION] AI resolved " f"'{query}' -> '{app.name}'")

                return app

        return None

    @staticmethod
    def _normalize(
        value: str,
    ) -> str:
        """
        Normalize an application name for comparison.
        """

        value = value.lower().strip()

        replacements = {
            "-": " ",
            "_": " ",
            ".": " ",
        }

        for old, new in replacements.items():
            value = value.replace(
                old,
                new,
            )

        return " ".join(value.split())

    @staticmethod
    def _tokens_match(
        query: str,
        application: str,
    ) -> bool:
        """
        Determine whether all meaningful query tokens
        occur within the application name.
        """

        query_tokens = set(query.split())

        application_tokens = set(application.split())

        if not query_tokens:
            return False

        return query_tokens.issubset(application_tokens)
