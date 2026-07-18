%global tl_name proofgraph
%global tl_revision 79642

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.1
Release:	%{tl_revision}.1
Summary:	Dependency graphs of the results of a mathematical article
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/proofgraph
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/proofgraph.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/proofgraph.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/proofgraph.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The proofgraph package automatically produces a graph of the
dependencies between the results (theorems, lemmas, propositions, and so
on) of a mathematical article. It requires no manual annotation: an edge
from one result to another is inferred whenever the proof of the former
refers to the latter through an ordinary cross-reference (\ref, \cref,
\autoref, \eqref, and similar), with a manual \uses command also
available for dependencies not expressed through a visible reference.
Citations of external work can optionally be captured as well. The
package writes a Graphviz .dot file describing the graph; with shell-
escape enabled it can additionally run Graphviz and embed the rendered
graph into the document. Nodes can be styled according to the type of
result, self-loops removed, specific citations suppressed, and chosen
nodes excluded.

