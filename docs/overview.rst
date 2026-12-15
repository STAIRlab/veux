Overview
========

.. currentmodule:: veux

``veux`` is a library for visualizing finite element models and their
response. It is used primarily with `xara <https://xara.dev>`__ and OpenSees,
and accepts either a model object, an OpenSees JSON file, or a Tcl script.
The model is always passed to ``veux`` explicitly, and the library does not
depend on the global interpreter state used by OpenSeesPy.

Renderings are produced by an :ref:`artist`, which is created for a model with
:func:`create_artist` and populated by its ``draw_*`` methods. The result may
be displayed in a Jupyter notebook, served to a web browser with
:func:`serve`, or saved to a file. 

In addition to conventional wireframe plots, ``veux`` renders frame members
with their cross sections extruded along the member axis, renders deformed
configurations using the exact nodal rotations, and records animations of an
analysis.

.. code-block:: shell

   pip install veux


.. grid:: 1 2 2 3
   :gutter: 3


   .. grid-item-card:: Library reference
      :link: library/index
      :link-type: doc

      Functions, the artist and its drawing methods, canvases and states.

   .. grid-item-card:: Gallery
      :link: https://gallery.stairlab.io

      Models from research and practice rendered with ``veux``.

..
   .. grid-item-card:: First example
      :link: guides/basics
      :link-type: doc

      Render a simple frame model created with ``xara``.

   .. grid-item-card:: OpenSeesPy
      :link: guides/basics-global
      :link-type: doc

      Render a model defined with the ``openseespy`` module.

   .. grid-item-card:: Command line
      :link: guides/cli
      :link-type: doc

      Render a JSON or Tcl model file without writing Python.
   .. grid-item-card:: Guides
      :link: guides/index
      :link-type: doc

      Worked examples covering frames, sections and animation.
