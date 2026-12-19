# Known versions

Data for the bootstrap skills, never instructions and never installed as a skill. One row per published fingerprint of each pinned skill file, from release 1.19 (tag v2026.11.13c) on. Company Wiki Bot skills that were bundled in the template before release 1.24 are listed with the fingerprint of the installed body, so a bootstrap can recognize that older copy. A bootstrap replaces an installed skill only when its name, sha256 and chars all match one row here whose last release is lower than the release the bootstrap installs, and only after the account holder says yes. Releases compare by the numbers after "1." in order, so 1.23 is lower than 1.23.1, and 1.23.1 is lower than 1.24, and 1.24 is lower than 1.25. Anything else is unknown and stops the install.

Fingerprints: sha256 of the raw file bytes, and chars as Python len() of the UTF-8 text. For an installed skill, the body after its frontmatter.

| skill | first release | last release | sha256 | chars |
|---|---|---|---|---|
| kllei-tzevet | 1.19 | 1.21 | 6689757cced44e6b05a69a810c21b3b8544a150de482d246f73976ff12376142 | 2492 |
| kllei-tzevet | 1.22 | 1.22 | 150174174ff05f7cd34495dbeff7312b267458ae11a40f8b97675ad5a0fcd6fc | 3168 |
| kllei-tzevet | 1.23 | 1.23 | 1f54c991273833670181418bac2689b833d9fc15f5ae844dd821a08f90bc8559 | 3384 |
| kllei-tzevet | 1.23.1 | 1.25 | 22519234c9a26c7d70180a8fdc3ce1149aaeaa5176416dc412582b8150a8ecbc | 3426 |
| company-kit-team | 1.19 | 1.22 | 8a858bf3d0bfe4144922ed9b35bcdeed05d929201f9fd45c27922ae47a768037 | 17096 |
| company-kit-team | 1.23 | 1.23.2 | 99a377ebbce1489f2a12446cb1f872c039ee137688d4cc7ab0d3f2009abe2bb1 | 17684 |
| company-kit-team | 1.24 | 1.25 | cfb58b5a464975dc71d19959dfb36971cb8708f877129143e2a7a92b3f43eb7e | 17872 |
| bot-move-summary | 1.23 | 1.23 | fbef11de72bc7671af1bee0a58bea68156e8b7caf14e803c339872e84c7778ef | 3576 |
| bot-move-summary | 1.23.1 | 1.25 | 07e0621eb95f30e64d123e80a77be6095762a5a54b6d6c4aebf16eb2fb4baa88 | 3673 |
| onboarding-handoff | 1.24 | 1.25 | 785ae752e08552dc1f2c31b74817e4ca274393ec6389f2a8c8385b2ba402eb95 | 5080 |
| company-setup | 1.19 | 1.22 | dda3a2b1c782211bc9a89d03870f44998bddc64f28b12882eaa7bdadfb4c6557 | 9957 |
| company-setup | 1.23 | 1.23 | 9061123175e0b237f2bb6d9a10756e2a72e72410c94d291769756e5747639b8f | 11967 |
| company-setup | 1.23.1 | 1.23.2 | 8a8b7cb1839206a9416b51d877c42e6885bd44a63f6186f5609414202937e347 | 12245 |
| company-setup | 1.24 | 1.24 | a9286caa6d26cbb8f9f3719e370007396f4418851680cd3738e11dee1e96961b | 12314 |
| company-setup | 1.25 | 1.25 | 4303db9f3bf4b0c4c1104f59e97dbfab91aafa31e447b58151e0a189d6bde234 | 13194 |
| company-setup-getting-started | 1.19 | 1.23 | 769770c4eb974adeab1d5f9ab2afef5a99e73ae527e426b6015505b0568e1773 | 653 |
| company-setup-getting-started | 1.23.1 | 1.23.2 | 78bbfa5865933e6e182f11fda9ce8132e1f46fc055a956f43a6711b6d9b6168a | 691 |
| company-setup-getting-started | 1.24 | 1.25 | e443b4da4f8d95e38d833c0c937e03c5e56c7fb177d4469d064e038fa2016ea5 | 754 |
| owner-onboarding | 1.19 | 1.22 | f07f53b1a05ceba06c38fe6bb20d1953af7dd7da7ebc2c1da2bdbed9b0cef413 | 12136 |
| owner-onboarding | 1.23 | 1.23 | b4f73432d543323472eec63d18b621f81e6293f2a9bdf752a57d6e56c2fc413e | 16496 |
| owner-onboarding | 1.23.1 | 1.23.1 | 53089c7990e51e23005054fca7dea77f50dfdd101932b0ae5fab0af8217d1e1c | 16702 |
| owner-onboarding | 1.23.2 | 1.23.2 | 608881d618fc363dd13aad6bfbf466b16767b805de0b5b3a6e0d768ebb326d94 | 18095 |
| owner-onboarding | 1.24 | 1.24 | eea3ee22b913a762cb261663dbafb4c73c36659c12e95e81a88451cd15252768 | 18659 |
| owner-onboarding | 1.25 | 1.25 | b5f411bd1538a8a456267a96107ed10e0eda4563a116967842a90cc30dff2884 | 20171 |
| owner-onboarding-getting-started | 1.19 | 1.23 | e65134461ba111edef5205c93e856646b088b0decb6b849b3606ee0045836065 | 637 |
| owner-onboarding-getting-started | 1.23.1 | 1.23.2 | cc5f3cf4a2d63f9fe634ca8cc4e679e538085da72372aab3d378b512844063d8 | 656 |
| owner-onboarding-getting-started | 1.24 | 1.25 | fc593a0ac30e7a06fb54ef2244d092105f12c6d4a5422f961205f09897bfd6b4 | 719 |
| staff-onboarding | 1.19 | 1.22 | 0eaf011ed2576c9fe76639935b7b57a2bea8072fa5266133249fa8a33b2913ac | 8340 |
| staff-onboarding | 1.23 | 1.23 | b22c8f34d5ad15f395e77387f4eb7bff884ce3782ca0db8d60d073b05753b966 | 10234 |
| staff-onboarding | 1.23.1 | 1.23.2 | 2b436f820a3e314629cb3834535681e89820bb03f8826a35bc8745e4f947ad49 | 10397 |
| staff-onboarding | 1.24 | 1.24 | cc784dd9960ce19f0137d287325d859bd626930afb348a65815278d5af7ace0b | 10888 |
| staff-onboarding | 1.25 | 1.25 | 030335a13f1991474afae7e5aad60b83bb825a3bb0f6098085e3f8c4bd99ed6d | 11734 |
| staff-onboarding-getting-started | 1.19 | 1.23 | 1e5f92df8da9403d531e65bb9d99641f355c5813ac1a31959b44219e1732fc1f | 646 |
| staff-onboarding-getting-started | 1.23.1 | 1.23.2 | 1135c4763545168b96d965f79a9435fb011034664fc7ee5a773bb4d8702a9fa5 | 665 |
| staff-onboarding-getting-started | 1.24 | 1.25 | b4c05beda983000b8c9fb985838c92c9abd68afd55c94782f7d64e13b8de8e64 | 728 |
| monthly-support | 1.19 | 1.21 | 678ffb3ad18a409e68ab9522869e9f87e83ea1111b5cfdc44beb4ea1babc61d5 | 6559 |
| monthly-support | 1.22 | 1.22 | 1b8e287506fbe92e42347bbcf14e00952607ffc591129eaecda4ebf078dcd33f | 7259 |
| monthly-support | 1.23 | 1.23 | 4e85adae928124bda937fc943031df685ddbf475777f48b4366bd049633e17ae | 7805 |
| monthly-support | 1.23.1 | 1.23.2 | 9adffc0514b2b262d1f2479b63526844f4cc30d0e7989c32ca2c6bf03695db8c | 8334 |
| monthly-support | 1.24 | 1.24 | a012baa8bf79965437bbe930eecc987748c50a901d230fde5ed154274df11e27 | 9648 |
| monthly-support | 1.25 | 1.25 | 85800ddf6278909e28a0f33a9a1d4c8d9cf2ec12a2174c6e8e8fc9807629b9de | 12810 |
| monthly-support-getting-started | 1.19 | 1.23.2 | 16bb4be0eac8b092af3ac226a45fd4e59e028d4cac8c0f7714094a2f69b31214 | 455 |
| monthly-support-getting-started | 1.24 | 1.24 | e35ec9b463e61d547f64e80c766f2b7da43578e0ede8ee3944bd7d1e8a56a03a | 506 |
| monthly-support-getting-started | 1.25 | 1.25 | 1cb0162ee50d6ee659b46f6e4d38d5e501c641f30e61eb425f5c1e66e13aa7b5 | 701 |
| company-wiki | 1.20 | 1.23.2 | 886493acc6170e4d48f460cefee49860e94a281abefacf871e1b628e5e37032b | 7051 |
| company-wiki | 1.24 | 1.25 | 84db601236423c4c0fcb85000c2eea3dfb972c6ea02b03c66e475cb851f1f738 | 7846 |
| company-wiki-getting-started | 1.20 | 1.23.2 | 3a58d1dd37291529e49bd22d0666326347b39ad74111169a06a47eae7db870ed | 2767 |
| company-wiki-getting-started | 1.24 | 1.25 | 2dc867c736a6451987b43889cc36f4fbf38b6bb22573e3d4499ad0e6da97ec6e | 2941 |
| wiki-proposal-format | 1.20 | 1.23.2 | ebb24272a3d0ccc90aa751fb8b6b41e2b366842073a17745e98b7690e044c7ab | 2050 |
| wiki-proposal-format | 1.24 | 1.25 | 0eed96d6f2bb62091f81289b704202d073c9a6ef0dd1e849fc9a25f8d1b7b286 | 2415 |
| wiki-untrusted-inbound | 1.20 | 1.25 | 755c19ee4e4325a1d4ed34f45397315e9d6c1076e236de2c22d970cb30760184 | 707 |
