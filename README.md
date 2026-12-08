# CHE120-Solitaire-Clone
Solitaire+Balatro hybrid for CHE120 final project.  Intended to be shared at project completion.
There were some issues with importing arcade into Spyder, so our solution will be entered here to ensure that it will use the version we coded in.

The solitaire code that we adapted runs using the arcade module. This module, or at least the version of the module used in our base code, doesn't run with newer Python versions. To run our code, Python 3.11 or 3.12 is required. Following these commands in anaconda prompt should properly download 3.12.

1. conda create -n arcade-env python=3.12 -c defaults -y
2. conda activate arcade-env
3. pip install arcade
