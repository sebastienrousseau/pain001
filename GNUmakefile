# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Unix install contract for pain001 (REPO-STANDARD.md C3.L3).
# GNU make reads GNUmakefile first and inherits all developer tasks from Makefile.
#
#   make install                      -> /usr/local
#   make PREFIX=$HOME/.local install  -> per-user install
#   make DESTDIR=/tmp/stage install   -> staged tree for packagers

include Makefile

PREFIX    ?= /usr/local
BINDIR    ?= $(PREFIX)/bin
MANDIR    ?= $(PREFIX)/share/man/man1
BASHCOMP  ?= $(PREFIX)/share/bash-completion/completions
ZSHCOMP   ?= $(PREFIX)/share/zsh/site-functions
FISHCOMP  ?= $(PREFIX)/share/fish/vendor_completions.d
DOCDIR    ?= $(PREFIX)/share/doc/pain001
INSTALL   ?= install
BUILD_DIR ?= build

.PHONY: all install uninstall

all: man completions

install: all
	$(INSTALL) -d $(DESTDIR)$(BINDIR) $(DESTDIR)$(MANDIR) \
		$(DESTDIR)$(BASHCOMP) $(DESTDIR)$(ZSHCOMP) $(DESTDIR)$(FISHCOMP) \
		$(DESTDIR)$(DOCDIR)
	printf '#!/bin/sh\nexec python3 -m pain001 "$$@"\n' > $(BUILD_DIR)/pain001-wrapper
	chmod 755 $(BUILD_DIR)/pain001-wrapper
	$(INSTALL) -m 755 $(BUILD_DIR)/pain001-wrapper $(DESTDIR)$(BINDIR)/pain001
	$(INSTALL) -m 644 $(BUILD_DIR)/man/pain001.1 $(DESTDIR)$(MANDIR)/pain001.1
	$(INSTALL) -m 644 $(BUILD_DIR)/completions/pain001.bash $(DESTDIR)$(BASHCOMP)/pain001
	$(INSTALL) -m 644 $(BUILD_DIR)/completions/_pain001 $(DESTDIR)$(ZSHCOMP)/_pain001
	$(INSTALL) -m 644 $(BUILD_DIR)/completions/pain001.fish $(DESTDIR)$(FISHCOMP)/pain001.fish
	$(INSTALL) -m 644 LICENSE LICENSE-APACHE LICENSE-MIT $(DESTDIR)$(DOCDIR)/

uninstall:
	rm -f $(DESTDIR)$(BINDIR)/pain001 \
		$(DESTDIR)$(MANDIR)/pain001.1 \
		$(DESTDIR)$(BASHCOMP)/pain001 \
		$(DESTDIR)$(ZSHCOMP)/_pain001 \
		$(DESTDIR)$(FISHCOMP)/pain001.fish \
		$(DESTDIR)$(DOCDIR)/LICENSE \
		$(DESTDIR)$(DOCDIR)/LICENSE-APACHE \
		$(DESTDIR)$(DOCDIR)/LICENSE-MIT
