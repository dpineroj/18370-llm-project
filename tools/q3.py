"""Question 3 uses the shared record lifecycle with the proxy's grade inverted."""

from tools.paths import RepoPaths


def paths_for_proxy(paths: RepoPaths) -> RepoPaths:
    return RepoPaths(paths.root, "q3")
