"""
Python file containing 'Node' class, i.e. where edges meet.
"""
from typing import Iterable, Optional
from matplotlib.figure import Figure
from matplotlib.axes import Axes

EUDEM_URL: str = 'https://api.opentopodata.org/v1/eudem25m'

class Node(list):
    def __init__(
        self,
        longitude: float,
        latitude: float,
        
        elevation: Optional[float] = None,
        edges: Optional[Iterable] = None,
        name: Optional[str] = None
    ): 
        self.longitude: float = longitude
        self.latitude:  float = latitude

        self.elevation: float = elevation
        self.fillElevation()

        self.name: str = name
        self.fillName()

        if edges is None: super().__init__()
        else:             super().__init__(edges)

    def assertIsNode(self) -> None:
        """
        Checks whether this Node instance's associated edges are unique and
        at least two are present.
        """
        assert len(self) > 2

    def fillElevation(self) -> None:
        """
        Replaces the 'elevation' attribute using data from the EU-DEM 
        database. 
        """
        from requests import get

        if self.elevation is None:
            response = get(
                EUDEM_URL, 
                params = {'locations': (self.longitude, self.latitude)},
            ).json()
            
            self.elevation: float = float(response['results']['elevation'])

    def fillName(self) -> None:
        """
        Replaces the 'name' attribute using the Node instance's memory
        location.
        """
        if self.name is None:
            self.name: str = f"Node [{hex(id(self))}]"

    def addToFigure(
        self,
        fig: Optional[tuple[Figure, Axes]] = None,
     ) -> tuple[Figure, Axes]:
        """
        Plots this Node onto a matplotlib figure. 
        """
        from matplotlib.pyplot import subplots, scatter

        if fig is None: fig = subplots()
        
        fig[1].scatter(self.longitude, self.latitude, label=str(self))

        return fig
