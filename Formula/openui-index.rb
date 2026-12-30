class OpenuiIndex < Formula
  desc "Search Open UI interaction references locally with SQLite FTS5"
  homepage "https://github.com/PeachyCad/openui-index"
  url "https://github.com/PeachyCad/openui-index/releases/download/v0.1.0/openui-index-0.1.0.tar.gz"
  version "0.1.0"
  sha256 "5a494e9eb7d2df8ded018f476a067ad4a7fe23161ccd1fdb3c03667bc7799f05"
  license "MIT"

  depends_on "python@3.13"

  def install
    python = Formula["python@3.13"].opt_bin/"python3.13"
    system python, "-c", "import sqlite3; sqlite3.connect(':memory:').execute('create virtual table t using fts5(x)')"
    libexec.install "src/openui_index"
    (share/"openui-index/skills").install "skills/openui"
    (bin/"openui-index").write <<~PYTHON
      #!#{python}
      import sys
      from pathlib import Path
      sys.path.insert(0, "#{opt_libexec}")
      from openui_index.cli import main
      raise SystemExit(main(prefix=Path("#{opt_prefix}")))
    PYTHON
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/openui-index --version")
    assert_path_exists share/"openui-index/skills/openui/SKILL.md"
    assert_match "initialized", shell_output("#{bin}/openui-index status --json")
  end
end
