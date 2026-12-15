.. _style:

Styles
^^^^^^

Several drawing methods accept a style object that sets the color and
appearance of what is drawn. These classes are defined in ``veux.style``.

.. autoclass:: veux.style.LineStyle

   Style of lines, such as element outlines.

   :param color: Line color.
   :param alpha: Opacity, from 0 (transparent) to 1 (opaque).
   :param width: Line width.

.. autoclass:: veux.style.MeshStyle

   Style of surfaces, such as shell elements and extruded frame elements.

   :param color: Surface color.
   :param alpha: Opacity, from 0 (transparent) to 1 (opaque).
   :param edges: Optional :class:`LineStyle` for the edges of the mesh.

.. autoclass:: veux.style.PointStyle

   Style of nodes and other points. This class is also available under the
   name ``NodeStyle``.

   :param color: Marker color.
   :param scale: Marker size, relative to the default.
   :param shape: Marker shape.
