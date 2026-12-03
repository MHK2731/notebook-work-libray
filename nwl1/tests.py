from pathlib import Path

from django.test import TestCase
from django.urls import reverse


class TenthPageTests(TestCase):
    def test_all_class_pages_render(self):
        template_root = Path(__file__).resolve().parent / "templates" / "nwl1" / "10th"
        templates = list(template_root.rglob("*.html"))

        for template in templates:
            page_path = template.relative_to(template_root).as_posix()
            if page_path == "10thHome.html":
                url = reverse("nwl1:10thHome")
            else:
                url = reverse("nwl1:10th-page", kwargs={"page_path": page_path})

            with self.subTest(page=page_path):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_pyq_pdf_is_served_as_pdf(self):
        url = reverse(
            "nwl1:10th-pdf",
            kwargs={
                "file_path": (
                    "2025C/question banks/Artificial_Intelligence/"
                    "Artificial_Intelligence.pdf"
                )
            },
        )

        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        response.close()

    def test_pyq_pdf_route_rejects_traversal(self):
        response = self.client.get("/10th/files/pyq/%2E%2E%2Fsettings.py")
        self.assertEqual(response.status_code, 404)

    def test_missing_class_page_returns_404(self):
        url = reverse("nwl1:10th-page", kwargs={"page_path": "missing.html"})
        self.assertEqual(self.client.get(url).status_code, 404)


class EleventhPageTests(TestCase):
    def test_all_class_pages_render(self):
        template_root = Path(__file__).resolve().parent / "templates" / "nwl1" / "11th"
        templates = list(template_root.rglob("*.html"))

        for template in templates:
            page_path = template.relative_to(template_root).as_posix()
            if page_path == "11th Home.html":
                url = reverse("nwl1:11thHome")
            else:
                url = reverse("nwl1:11th-page", kwargs={"page_path": page_path})

            with self.subTest(page=page_path):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_missing_pdf_returns_404(self):
        url = reverse(
            "nwl1:11th-pdf",
            kwargs={"file_path": "Accountancy/accountancy recap.pdf"},
        )

        self.assertEqual(self.client.get(url).status_code, 404)

    def test_accountancy_pages_do_not_link_to_missing_pdfs(self):
        for page_path in ("Accountancy.html", "acc.html"):
            with self.subTest(page=page_path):
                response = self.client.get(
                    reverse("nwl1:11th-page", kwargs={"page_path": page_path})
                )
                self.assertEqual(response.status_code, 200)
                self.assertNotContains(response, "/11th/files/pdf/")

    def test_pdf_route_rejects_traversal(self):
        response = self.client.get("/11th/files/pdf/%2E%2E%2Fsettings.py")
        self.assertEqual(response.status_code, 404)

    def test_missing_class_page_returns_404(self):
        url = reverse("nwl1:11th-page", kwargs={"page_path": "missing.html"})
        self.assertEqual(self.client.get(url).status_code, 404)


class RemainingGradePageTests(TestCase):
    def test_all_class_pages_render(self):
        template_root = Path(__file__).resolve().parent / "templates" / "nwl1"
        for grade in ("12th", "1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th"):
            grade_root = template_root / grade
            home_template = f"{grade} Home.html" if grade == "12th" else f"{grade}Home.html"
            for template in grade_root.glob("*.html"):
                page_path = template.name
                if page_path == home_template:
                    url = reverse(f"nwl1:{grade}Home")
                else:
                    url = reverse(
                        f"nwl1:{grade}-page",
                        kwargs={"page_path": page_path},
                    )

                with self.subTest(grade=grade, page=page_path):
                    self.assertEqual(self.client.get(url).status_code, 200)

    def test_missing_twelfth_pdf_returns_404(self):
        url = reverse(
            "nwl1:12th-pdf",
            kwargs={"file_path": "Accountancy/accountancy recap.pdf"},
        )
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_twelfth_accountancy_pages_do_not_link_to_missing_pdfs(self):
        for page_path in ("Accountancy.html", "acc.html"):
            with self.subTest(page=page_path):
                response = self.client.get(
                    reverse("nwl1:12th-page", kwargs={"page_path": page_path})
                )
                self.assertEqual(response.status_code, 200)
                self.assertNotContains(response, "/12th/files/pdf/")

    def test_twelfth_pdf_route_rejects_traversal(self):
        response = self.client.get("/12th/files/pdf/%2E%2E%2Fsettings.py")
        self.assertEqual(response.status_code, 404)
