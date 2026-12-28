# How long have open jobs been open?

On 27 December 2026 I read the public career pages of 6,243 companies. They had 422,215 open jobs, and 418,810 of them say when they were posted.

![Bar chart: 36.0% of open jobs were posted in the last 30 days, 28.8% 31 to 90 days ago, 14.5% 91 to 180 days ago, 10.5% 181 days to a year ago, and 10.2% more than a year ago](job-ages.png)

- **10.2% were posted more than a year ago.** For 3.9%, it was more than two years.
- The median job has been open for 53 days.
- **Half of the old ones belong to 20 companies.** Without those 20, the share over a year drops from 10.2% to 6.1%.
- 43% of the companies have at least one job that is over a year old.

An old posting is not always a fake one. Some companies keep a single ad open because they hire for that role all the time, and some just forget to close it. The date cannot tell you which. It does tell you that it is worth asking before you spend an evening on the application.

## Check a company

```
python check_company.py figma
```

```
Figma: 152 open jobs, 22 posted more than a year ago

   786 days  Account Executive, Mid-Market (Berlin, Germany)
   713 days  Account Executive, Mid-Market (London, United Kingdom)
   697 days  Account Executive, Enterprise
```

You need Python 3.9 or newer and nothing else. It reads the jobs live, so your numbers will differ from the ones above. It covers Greenhouse, Ashby, Lever, Recruitee and Breezy HR.

## By hiring system

| System | Companies | Jobs with a date | Median days open | Over 90 days | Over a year |
|---|---|---|---|---|---|
| SmartRecruiters | 930 | 193,014 | 41 | 31.2% | 11.0% |
| Greenhouse | 1,498 | 125,831 | 62 | 39.0% | 8.8% |
| Ashby | 1,771 | 45,765 | 54 | 31.7% | 3.3% |
| Lever | 244 | 19,010 | 51 | 38.9% | 17.2% |
| Recruitee | 694 | 15,578 | 82 | 47.0% | 14.1% |
| Teamtailor | 538 | 9,413 | 59 | 37.7% | 10.0% |
| Personio | 400 | 8,870 | 139 | 59.3% | 29.0% |
| Breezy HR | 72 | 1,329 | 39 | 29.5% | 5.0% |

Do not read this as a ranking of the systems. Lever and Personio give the date when the job was created, not when it was published, so their jobs look older. Leaving those two out, the share over a year is 9.5%.

## Files

- `companies.csv`: the 6,243 companies with their hiring system, career page, public job feed and number of open jobs. The company name is empty when the feed does not include it.
- `job_ages.csv`: the table above with more cut-offs.
- `check_company.py`: the script.

## What this does not cover

- The companies come from career page addresses found in the public Common Crawl index. Companies that are not in that index are missing, and so is everyone on Workday, iCIMS or their own system. For Greenhouse and Personio I kept only the companies with the most openings.
- I only kept companies that had posted at least one job since June 2026. Abandoned career pages are out, so the real share of old jobs is probably higher.
- I removed nine demo and test accounts. There may be others.
- Pinpoint does not give dates, so its 96 companies are in the list but not in the percentages.
- A company can close a job and post it again with a new date. Those count as new here.
- It is a single day, 27 December. Other months may look different.

## Getting the jobs themselves

I read the pages with a tool of mine, now called [Career Site Jobs](https://apify.com/luisity/company-jobs-monitor). It is paid, $2 per 1,000 jobs. You type a job title and get the matching jobs as a spreadsheet, from these companies and about 6,000 more, and it can send you only the new ones each day. For one or two companies the script here is enough.

Found a mistake, or want a company added? Open an issue.

The data is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the script under the MIT license. Not affiliated with any of the hiring systems.
