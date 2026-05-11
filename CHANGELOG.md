# CHANGELOG

## v2.1.16

- ARQ-189: changelog by cycle (vMAJOR.MINOR)

Pick the previous tag in the same release cycle as NEW_TAG (vX.Y.*)
instead of the last reachable tag from `git describe --tags --abbrev=0`.
This keeps hotfix branches isolated and avoids changelog gaps when tags
from a newer cycle are reachable in HEAD's ancestry.

Falls back to the previous behavior when no prior tag in the cycle
exists (first release of a cycle).

- find_previous_cycle_tag.py: parser+selector for vMAJOR.MINOR.RELEASE-BUILD[bBETA]
- entrypoint.sh: use the selector with fallback
- Dockerfile: COPY the new helper into the image

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>


## v2.1.15

- added FORCE option to create version ignoring commit count in action.yml inputs


## v2.1.14

- added FORCE option to create version ignoring commit count, and added output to check if have new commits outside the action


## v2.1.13

- Update .version

## v2.1.11

- Update .version

## v2.1.12

- Update entrypoint.sh
- Update entrypoint.sh
- New Version: v2.1.11

- Update entrypoint.sh
- New Version: v2.1.10

- Update create_tag.py
- New Version: v2.1.9

- Update entrypoint.sh
- New Version: v2.1.8

- Mudança repo
- New Version: v2.1.7

- Update create_tag.py

## v2.1.11

- Update entrypoint.sh
- New Version: v2.1.10

- Update create_tag.py
- New Version: v2.1.9

- Update entrypoint.sh
- New Version: v2.1.8

- Mudança repo
- New Version: v2.1.7

- Update create_tag.py

## v2.1.10

- Update create_tag.py

## v2.1.9

- Update entrypoint.sh
- New Version: v2.1.8

- Mudança repo
- New Version: v2.1.7

- Update create_tag.py

## v2.1.8

- Mudança repo
- New Version: v2.1.7

- Update create_tag.py

## v2.1.7

- Update create_tag.py

## v2.1.6

- Update entrypoint.sh
- New Version: v2.1.5


## v2.1.5

- Update action.yml
- Update action.yml
- Update README.md
- Update entrypoint.sh
- Update action.yml
- Update entrypoint.sh
- Update entrypoint.sh
- Update README.md
- Update entrypoint.sh

## v2.1.4

- Update entrypoint.sh

## v2.1.3

- Update entrypoint.sh

## v2.1.2

- Fixed path to run create_tag.py


## v2.1.1

- Fixed version file.

- New Version: v2.1.

- Added to print payload

- New Version: v2.1.

- Added print to r.json to show output

- New Version: v2.1.

- Fixed usage of pip3 in entrypoint

- New Version: v2.1.

- Moved api access to a python script


## v2.1.

- Added to print payload

- New Version: v2.1.

- Added print to r.json to show output

- New Version: v2.1.

- Fixed usage of pip3 in entrypoint

- New Version: v2.1.

- Moved api access to a python script


## v2.1.

- Added print to r.json to show output

- New Version: v2.1.

- Fixed usage of pip3 in entrypoint

- New Version: v2.1.

- Moved api access to a python script


## v2.1.

- Fixed usage of pip3 in entrypoint

- New Version: v2.1.

- Moved api access to a python script


## v2.1.

- Moved api access to a python script


## v2.0.11

- Using --data-raw option to post commit messages


## v2.0.10

- Added escaping char to < and >


## v2.0.9

- Added --data-urlencode to curl

- New Version: v2.0.8

- Added escaping char to < and >

- New Version: v2.0.7

- Added escaping char to < and >


## v2.0.8

- Added escaping char to < and >

- New Version: v2.0.7

- Added escaping char to < and >


## v2.0.7

- Added escaping char to < and >


## v2.0.6

- Fixed to git add CHANGELOG when it is created for the first time


## v2.0.5

- Removing m modifier from sed

- New Version: v2.0.4

- Fixed replace to search for all ocurrences of "


## v2.0.4

- Fixed replace to search for all ocurrences of "


## v2.0.3

- Added escaping to " char when to be ablew to create api json to generate tag


## v2.0.2

- Added token setting


## v2.0.1

- Fixed commit message

- Bugfix

- Changed fetch-depth from 10 to 0 to be able to list tags
- Added missing variable TEMP_FILE to entrypoint.sh

- Fixed action.yml

- Fixing worflow checkout token

- Major fixes

- Added commit count verification
- Added new option: COMMIT_MESSAGE
- Added wildcard for commit message: :new_version and :last_version
- Removed useless bare clone. Right usage is to setup fetch-depth in actions/checkout@v2


## v1.1.12

- Commiting from cloned repository


## v1.1.11

- Fixed git clone bare e git push


## v1.1.10


## v1.1.9


## v1.1.8


## v1.1.7


## v1.1.6


## v1.1.5


## v1.1.4


## v1.1.3


## v1.1.2


## v1.1.1


## v1.0.21

- Updating changelog generation


## v1.0.20

- Java


## v1.0.19

- Java


## v1.0.18

- Gradle testing


## v1.0.17

- Updated README.md

Removed new line from the end of the file

- Updated README.md

Added new line in the end of the file


## v1.0.16

- Update README.md

## v1.0.15

- Improvment of entrypoint script


## v1.0.14

- Updated README.md


## v1.0.13

- Updated entrypoint

- Updated build.sh


## v1.0.12

- Teste update version

- Added build.sh

Changed action to get the script that will increase version


## v1.0.11

- Changed version.properties

Increased patch number to 11

- Added version.proerties

Added file to control current version


## v1.0.9

- Teste geração changelog

Gerando o changelog da versão 1.0.9


## v1.0.8

- Testing chengelog

- Testing chengelog

- Entrega da versão v1.0.6

- Testing chengelog


## v1.0.6

- Testing chengelog


## v1.0.6


## v1.0.5


## v1.0.4


## v1.0.4


## v1.0.3



