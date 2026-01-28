;;; Copyright (C) 2026 by Avishek Gorai <avishekgorai@myyahoo.com>
;;;
;;; passphrase-generator is free software: you can redistribute it and/or modify
;;; it under the terms of the GNU General Public License as published by
;;; the Free Software Foundation, either version 3 of the License, or
;;; (at your option) any later version.
;;;
;;; passphrase-generator is distributed in the hope that it will be useful,
;;; but WITHOUT ANY WARRANTY; without even the implied warranty of
;;; MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
;;; GNU General Public License for more details.
;;;
;;; You should have received a copy of the GNU General Public License
;;; along with passphrase-generator.  If not, see <https://www.gnu.org/licenses/>.

(asdf:defsystem passphrase-generator
  :description "A passphrase generator, because passwords are hard to remember."
  :author "Avishek Gorai <avishekgorai@myyahoo.com>"
  :license  "GPL-v3.0-or-later"
  :version "0.0.1"
  :serial t
  :depends-on (mcclim)
  :components ((:file "package")
               (:file "passphrase-generator")))
