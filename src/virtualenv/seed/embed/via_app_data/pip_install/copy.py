from __future__ import annotations

import os
from pathlib import Path
from typing import TYPE_CHECKING

from virtualenv.util.path import copy

from .base import PipInstall

if TYPE_CHECKING:
    from collections.abc import Generator


class CopyPipInstall(PipInstall):
    def _sync(self, src: Path, dst: Path) -> None:
        pass

    def _generate_new_files(self) -> set[Path]:
        # create the pyc files
        pass

    def _cache_files(self) -> Generator[Path, None, None]:
        pass

    def _fix_records(self, extra_record_data: set[Path]) -> None:
        pass


__all__ = [
    "CopyPipInstall",
]
