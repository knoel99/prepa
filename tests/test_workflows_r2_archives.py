from __future__ import annotations

from pathlib import Path

RACINE = Path(__file__).parents[1]
ENDPOINT_ARCHIVES = (
    "${{ secrets.R2_ARCHIVES_ENDPOINT || secrets.R2_ENDPOINT_URL || secrets.R2_ENDPOINT "
    "|| format('https://{0}.r2.cloudflarestorage.com', secrets.R2_ACCOUNT_ID) }}"
)


def test_publication_sujets_lit_endpoint_archives_dabord():
    workflow = (RACINE / ".github/workflows/publication-sujets.yml").read_text()
    assert f"R2_ARCHIVES_ENDPOINT: {ENDPOINT_ARCHIVES}" in workflow
    assert "R2_DIFFUSION_ENDPOINT: ${{ secrets.R2_ENDPOINT_URL || secrets.R2_ENDPOINT" in workflow


def test_archivage_prive_accepte_endpoint_archives():
    workflow = (RACINE / ".github/workflows/archiver-vers-r2-prive.yml").read_text()
    assert "R2_ARCHIVES_ENDPOINT: ${{ secrets.R2_ARCHIVES_ENDPOINT }}" in workflow
    assert '[ -z "${R2_ARCHIVES_ENDPOINT}" ]' in workflow
    assert f"R2_ARCHIVES_ENDPOINT: {ENDPOINT_ARCHIVES}" in workflow
