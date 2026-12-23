# frozen_string_literal: true

Gem::Specification.new do |spec|
  spec.name     = "amibbs_theme"
  spec.version  = "0.1.0"
  spec.authors  = ["Daniel Palmer"]
  spec.email    = ["me@0x0f.com"]
  spec.summary  = "An oldskool Amiga BBS theme for Jekyll."
  spec.homepage = "https://thingy.jp/"

  spec.files = Dir["{_layouts,_includes,assets}/**/*", "README.md"]

  spec.add_runtime_dependency "jekyll", ">= 3.9", "< 5.0"
end
