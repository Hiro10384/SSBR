"""allow the unified thesis and patent registry contract

Revision ID: 20260723_0003
Revises: 20260713_0002
Create Date: 2026-07-23

This revision is deliberately transitional: it permits both the old
language-split thesis values and the new unified values while the immutable
replacement release is prepared.  The activation tool updates every formal
record under the same maintenance lock.  Application code allocates only the
new values.
"""

from alembic import op


revision = "20260723_0003"
down_revision = "20260713_0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.drop_constraint(
        "ck_document_records_visible_id", "document_records", type_="check"
    )
    op.drop_constraint(
        "ck_document_records_type_match", "document_records", type_="check"
    )
    op.drop_constraint(
        "ck_document_records_library", "document_records", type_="check"
    )

    op.create_check_constraint(
        "ck_document_records_library",
        "document_records",
        "library in ('journal','thesis','patent','cn_thesis','en_thesis')",
    )
    op.create_check_constraint(
        "ck_document_records_type_match",
        "document_records",
        "(library = 'journal' and document_type = 'journal_article') or "
        "(library = 'thesis' and document_type = 'thesis') or "
        "(library = 'patent' and document_type = 'patent') or "
        "(library = 'cn_thesis' and document_type = 'cn_thesis') or "
        "(library = 'en_thesis' and document_type = 'en_thesis')",
    )
    op.create_check_constraint(
        "ck_document_records_visible_id",
        "document_records",
        "visible_id is null or "
        "(library = 'journal' and visible_id like 'Journal-%') or "
        "(library = 'thesis' and visible_id like 'Thesis-%') or "
        "(library = 'patent' and visible_id like 'Patent-%') or "
        "(library = 'cn_thesis' and visible_id like 'CN_Thesis-%') or "
        "(library = 'en_thesis' and visible_id like 'EN_Thesis-%')",
    )


def downgrade() -> None:
    op.drop_constraint(
        "ck_document_records_visible_id", "document_records", type_="check"
    )
    op.drop_constraint(
        "ck_document_records_type_match", "document_records", type_="check"
    )
    op.drop_constraint(
        "ck_document_records_library", "document_records", type_="check"
    )

    op.create_check_constraint(
        "ck_document_records_library",
        "document_records",
        "library in ('journal','cn_thesis','en_thesis')",
    )
    op.create_check_constraint(
        "ck_document_records_type_match",
        "document_records",
        "(library = 'journal' and document_type = 'journal_article') or "
        "(library = 'cn_thesis' and document_type = 'cn_thesis') or "
        "(library = 'en_thesis' and document_type = 'en_thesis')",
    )
    op.create_check_constraint(
        "ck_document_records_visible_id",
        "document_records",
        "visible_id is null or "
        "(library = 'journal' and visible_id like 'Journal-%') or "
        "(library = 'cn_thesis' and visible_id like 'CN_Thesis-%') or "
        "(library = 'en_thesis' and visible_id like 'EN_Thesis-%')",
    )
