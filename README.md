# Team Spring · Hack4Healthcare 2022

**Second runner-up · NPR 20,000 · July 29–30, 2022 · Pulchowk, Nepal**

[View the showcase](https://sudip-s.github.io/TeamSpring/) · [Browse the Django source](forum/) · [Mausam Basnet’s original repository](https://github.com/basnetmausam/forum-django)

Team Spring built a prototype where healthcare workers could ask colleagues and other experienced health professionals about problems, everyday challenges. Users could post a question, organize discussions by category or tag, search by title and reply in a thread. This could also potentially help in reducing the misdiagnosis and delayed diagnosis and ultimately saving lives. 

## Team and source

Mausam Basnet led the team and maintained the original Django repository with team members Sudip seth, Bhawana Sen and Ashutosh Sedhai.

The [forum directory](forum/) preserves the web source with Mausam Basnet’s permission and the upstream Git history. Its contents match [upstream commit 98338ac](https://github.com/basnetmausam/forum-django/tree/98338ac0885f5018704984cf2b7f4aed7b139c7f). The [July 2022 README](https://github.com/basnetmausam/forum-django/blob/783f4cd/README.md) includes an earlier acknowledgement to @eticialima. This archive adds no new license to third-party work.

The event coverage describes a mobile and web prototype. Only the Django web project has been recovered here. This repository originally carried the AsianHack 2022 description. The award documented here belongs to the separate Hack4Healthcare event.

## Explore the code

| Component | Where to start |
| --- | --- |
| User accounts | [Custom user model](forum/accounts/models.py) |
| Posts, tags and replies | [Discussion models](forum/post/models.py) |
| Search and thread views | [Home views](forum/home/views.py) |
| Static portfolio site | [GitHub Pages files](docs/) |

## Verify the archive locally

The 2022 dependencies are historical. Keep this prototype offline and use fictional data only. GitHub Pages serves the static showcase. It runs no Django server.

In a fresh Python 3.12 virtual environment, run these commands from the repository root.

```sh
python -m pip install -r requirements-verify.txt
python verify_forum.py
```

The smoke test uses an in-memory SQLite database and a temporary test user. It checks migrations, title search, thread display and comment submission. The test environment uses Django 3.2.25 and a Pillow compatibility alias. The original requirements remain in the archived folder. This test does not establish production readiness.

## Coverage

- [ICT Samachar · August 1, 2022](https://ictsamachar.com/news-details/11852/2022-08-01) reports the placement and prize and lists the team members, including Sudip Seth.
- [Global Digital Health Hub · August 2, 2022](https://gdhub.org/gdhub-nepal-hack4healthcare%EF%BF%BC/) describes the hackathon, the runner-up teams and Team Spring’s prototype.

## Event photographs

Global Digital Health Hub published both photographs from the July 29–30, 2022 event at The Entrance Café in Pulchowk.

- [Team Spring receiving the award](https://gdhub.org/wp-content/uploads/2022/08/Screenshot-2022-08-02-at-16.29.32.png) · The cheque names Team Spring as second runner-up and shows the NPR 20,000 prize.
- [Hackathon group photograph](https://gdhub.org/wp-content/uploads/2022/08/Screenshot-2022-08-02-at-16.31.37.png) · Participants and organizers at the event.
