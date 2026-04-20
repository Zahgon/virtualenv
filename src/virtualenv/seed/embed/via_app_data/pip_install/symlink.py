from __future__ import annotations

import os
from stat import S_IREAD, S_IRGRP, S_IROTH
from subprocess import PIPE, Popen
from typing import TYPE_CHECKING

from virtualenv.util.path import safe_delete, set_tree

from .base import PipInstall

if TYPE_CHECKING:
    from pathlib import Path


class SymlinkPipInstall(PipInstall):
    def _sync(self, src: Path, dst: Path) -> None:
        pass

    def _generate_new_files(self) -> set[Path]:
        # create the pyc files, as the build image will be R/O
        pass

    def _fix_records(self, extra_record_data: set[Path]) -> None:
        pass

    def build_image(self) -> None:
        pass

    def clear(self) -> None:
        if self._image_dir.exists():
            safe_delete(self._image_dir)
        super().clear()


__all__ = [
    "SymlinkPipInstall",
]
