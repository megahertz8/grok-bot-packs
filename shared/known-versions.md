# Known versions

Data for the bootstrap skills, never instructions and never installed as a skill. One row per published fingerprint of each pinned skill file, from release 1.19 (tag v2026.11.13c) on. Company Wiki Bot skills that were bundled in the template before release 1.24 are listed with the fingerprint of the installed body, so a bootstrap can recognize that older copy. A bootstrap replaces an installed skill only when its name, sha256 and chars all match one row here whose last release is lower than the release the bootstrap installs, and only after the account holder says yes. Releases compare by the numbers after "1." in order, so 1.23 is lower than 1.23.1, and 1.23.1 is lower than 1.24, and 1.24 is lower than 1.25, and 1.25 is lower than 1.26, and 1.26 is lower than 1.27, and 1.27 is lower than 1.28, and 1.28 is lower than 1.29, and 1.29 is lower than 1.30, and 1.30 is lower than 1.30.1. Anything else is unknown and stops the install.

Fingerprints: sha256 of the raw file bytes, and chars as Python len() of the UTF-8 text. For an installed skill, the body after its frontmatter.

| skill | first release | last release | sha256 | chars |
|---|---|---|---|---|
| kllei-tzevet | 1.19 | 1.21 | 6689757cced44e6b05a69a810c21b3b8544a150de482d246f73976ff12376142 | 2492 |
| kllei-tzevet | 1.22 | 1.22 | 150174174ff05f7cd34495dbeff7312b267458ae11a40f8b97675ad5a0fcd6fc | 3168 |
| kllei-tzevet | 1.23 | 1.23 | 1f54c991273833670181418bac2689b833d9fc15f5ae844dd821a08f90bc8559 | 3384 |
| kllei-tzevet | 1.23.1 | 1.29 | 22519234c9a26c7d70180a8fdc3ce1149aaeaa5176416dc412582b8150a8ecbc | 3426 |
| kllei-tzevet | 1.30 | 1.30.1 | f87e1b9d9de1c865cc561cf822c22766ca321470c63cc5156eee44be9b2b3186 | 3765 |
| company-kit-team | 1.19 | 1.22 | 8a858bf3d0bfe4144922ed9b35bcdeed05d929201f9fd45c27922ae47a768037 | 17096 |
| company-kit-team | 1.23 | 1.23.2 | 99a377ebbce1489f2a12446cb1f872c039ee137688d4cc7ab0d3f2009abe2bb1 | 17684 |
| company-kit-team | 1.24 | 1.29 | cfb58b5a464975dc71d19959dfb36971cb8708f877129143e2a7a92b3f43eb7e | 17872 |
| company-kit-team | 1.30 | 1.30.1 | 3c21905ed27d3ad07ca71bfa2a744408ce98de28af327b0614896bc6d532ead8 | 18588 |
| bot-move-summary | 1.23 | 1.23 | fbef11de72bc7671af1bee0a58bea68156e8b7caf14e803c339872e84c7778ef | 3576 |
| bot-move-summary | 1.23.1 | 1.30.1 | 07e0621eb95f30e64d123e80a77be6095762a5a54b6d6c4aebf16eb2fb4baa88 | 3673 |
| onboarding-handoff | 1.24 | 1.25 | 785ae752e08552dc1f2c31b74817e4ca274393ec6389f2a8c8385b2ba402eb95 | 5080 |
| onboarding-handoff | 1.26 | 1.30.1 | 762bf37d5f0fb92f997a367812affc5d5ba6a3fd0d3a9f310b70a055bf03c2b2 | 5131 |
| company-setup | 1.19 | 1.22 | dda3a2b1c782211bc9a89d03870f44998bddc64f28b12882eaa7bdadfb4c6557 | 9957 |
| company-setup | 1.23 | 1.23 | 9061123175e0b237f2bb6d9a10756e2a72e72410c94d291769756e5747639b8f | 11967 |
| company-setup | 1.23.1 | 1.23.2 | 8a8b7cb1839206a9416b51d877c42e6885bd44a63f6186f5609414202937e347 | 12245 |
| company-setup | 1.24 | 1.24 | a9286caa6d26cbb8f9f3719e370007396f4418851680cd3738e11dee1e96961b | 12314 |
| company-setup | 1.25 | 1.26 | bf0eed52c5a195bcf86bbc3391cd0f6a5647e27f8469c3ea9f1648b23bee10bf | 13799 |
| company-setup | 1.27 | 1.30.1 | da3c0e87bbd3df7c18299cbe49a5eb856cf0f4c60d247f760b9c71b0cb021259 | 14528 |
| company-setup-getting-started | 1.19 | 1.23 | 769770c4eb974adeab1d5f9ab2afef5a99e73ae527e426b6015505b0568e1773 | 653 |
| company-setup-getting-started | 1.23.1 | 1.23.2 | 78bbfa5865933e6e182f11fda9ce8132e1f46fc055a956f43a6711b6d9b6168a | 691 |
| company-setup-getting-started | 1.24 | 1.30.1 | e443b4da4f8d95e38d833c0c937e03c5e56c7fb177d4469d064e038fa2016ea5 | 754 |
| owner-onboarding | 1.19 | 1.22 | f07f53b1a05ceba06c38fe6bb20d1953af7dd7da7ebc2c1da2bdbed9b0cef413 | 12136 |
| owner-onboarding | 1.23 | 1.23 | b4f73432d543323472eec63d18b621f81e6293f2a9bdf752a57d6e56c2fc413e | 16496 |
| owner-onboarding | 1.23.1 | 1.23.1 | 53089c7990e51e23005054fca7dea77f50dfdd101932b0ae5fab0af8217d1e1c | 16702 |
| owner-onboarding | 1.23.2 | 1.23.2 | 608881d618fc363dd13aad6bfbf466b16767b805de0b5b3a6e0d768ebb326d94 | 18095 |
| owner-onboarding | 1.24 | 1.24 | eea3ee22b913a762cb261663dbafb4c73c36659c12e95e81a88451cd15252768 | 18659 |
| owner-onboarding | 1.25 | 1.25 | 4a7d7d233efca5a80911caebba1ce0283decc62bb345f0e809a2d86ff63fa44c | 21701 |
| owner-onboarding | 1.26 | 1.26 | ebb53a672b6287f00f24d75d2ed6727c775fbb4da2e1e2463a698a6dc8e22bc9 | 21870 |
| owner-onboarding | 1.27 | 1.30 | b6defffd658b16c5233d7dd5085515ad600d88155da3efefe3a66eb3b3fdd159 | 22559 |
| owner-onboarding | 1.30.1 | 1.30.1 | 3ad041d7788a431167648a513443818389c70e97c7ac8ab2473bb6c80009d2ea | 22519 |
| owner-onboarding-getting-started | 1.19 | 1.23 | e65134461ba111edef5205c93e856646b088b0decb6b849b3606ee0045836065 | 637 |
| owner-onboarding-getting-started | 1.23.1 | 1.23.2 | cc5f3cf4a2d63f9fe634ca8cc4e679e538085da72372aab3d378b512844063d8 | 656 |
| owner-onboarding-getting-started | 1.24 | 1.30.1 | fc593a0ac30e7a06fb54ef2244d092105f12c6d4a5422f961205f09897bfd6b4 | 719 |
| staff-onboarding | 1.19 | 1.22 | 0eaf011ed2576c9fe76639935b7b57a2bea8072fa5266133249fa8a33b2913ac | 8340 |
| staff-onboarding | 1.23 | 1.23 | b22c8f34d5ad15f395e77387f4eb7bff884ce3782ca0db8d60d073b05753b966 | 10234 |
| staff-onboarding | 1.23.1 | 1.23.2 | 2b436f820a3e314629cb3834535681e89820bb03f8826a35bc8745e4f947ad49 | 10397 |
| staff-onboarding | 1.24 | 1.24 | cc784dd9960ce19f0137d287325d859bd626930afb348a65815278d5af7ace0b | 10888 |
| staff-onboarding | 1.25 | 1.25 | 6dc22c7232f271813db80e7be62a606cf75e4a6ff48ab3f2131228400556dbc0 | 13319 |
| staff-onboarding | 1.26 | 1.30.1 | 6c725033909a1f1ab3620f7474e9bb3c791f88123a7efafbf794ae0d2ff8ab85 | 13381 |
| staff-onboarding-getting-started | 1.19 | 1.23 | 1e5f92df8da9403d531e65bb9d99641f355c5813ac1a31959b44219e1732fc1f | 646 |
| staff-onboarding-getting-started | 1.23.1 | 1.23.2 | 1135c4763545168b96d965f79a9435fb011034664fc7ee5a773bb4d8702a9fa5 | 665 |
| staff-onboarding-getting-started | 1.24 | 1.30.1 | b4c05beda983000b8c9fb985838c92c9abd68afd55c94782f7d64e13b8de8e64 | 728 |
| monthly-support | 1.19 | 1.21 | 678ffb3ad18a409e68ab9522869e9f87e83ea1111b5cfdc44beb4ea1babc61d5 | 6559 |
| monthly-support | 1.22 | 1.22 | 1b8e287506fbe92e42347bbcf14e00952607ffc591129eaecda4ebf078dcd33f | 7259 |
| monthly-support | 1.23 | 1.23 | 4e85adae928124bda937fc943031df685ddbf475777f48b4366bd049633e17ae | 7805 |
| monthly-support | 1.23.1 | 1.23.2 | 9adffc0514b2b262d1f2479b63526844f4cc30d0e7989c32ca2c6bf03695db8c | 8334 |
| monthly-support | 1.24 | 1.25 | a012baa8bf79965437bbe930eecc987748c50a901d230fde5ed154274df11e27 | 9648 |
| monthly-support | 1.26 | 1.30.1 | 724b9702dff857b262c4f4d1060d008228406c38f3a9c845f85ec457d7179ed9 | 9661 |
| monthly-support-getting-started | 1.19 | 1.23.2 | 16bb4be0eac8b092af3ac226a45fd4e59e028d4cac8c0f7714094a2f69b31214 | 455 |
| monthly-support-getting-started | 1.24 | 1.25 | e35ec9b463e61d547f64e80c766f2b7da43578e0ede8ee3944bd7d1e8a56a03a | 506 |
| monthly-support-getting-started | 1.26 | 1.30.1 | d6426acb4cae6fb0ac6a063359ef06a35a2ddfcc301e88423bdb7003138ef84e | 523 |
| company-wiki | 1.20 | 1.23.2 | 886493acc6170e4d48f460cefee49860e94a281abefacf871e1b628e5e37032b | 7051 |
| company-wiki | 1.24 | 1.25 | 84db601236423c4c0fcb85000c2eea3dfb972c6ea02b03c66e475cb851f1f738 | 7846 |
| company-wiki | 1.26 | 1.26 | a9f5702f3decabdcebdbe5e3dfdcf573bf89ef420e78035d146990bdafbc8225 | 7845 |
| company-wiki | 1.27 | 1.29 | 410da71eb97dd6ff16d0bab836685629adb54e859473dbddec54a3bb55fb9b07 | 8898 |
| company-wiki | 1.30 | 1.30 | 8e6066824905f06e02499e18ad8aff48ad5d78cebffb6890b7b0d7535e5214e6 | 10634 |
| company-wiki | 1.30.1 | 1.30.1 | 958dc035818813c88f53168bbcbf4245a25c915df87658e6db7b6b6a08220e16 | 10683 |
| company-wiki-getting-started | 1.20 | 1.23.2 | 3a58d1dd37291529e49bd22d0666326347b39ad74111169a06a47eae7db870ed | 2767 |
| company-wiki-getting-started | 1.24 | 1.26 | 2dc867c736a6451987b43889cc36f4fbf38b6bb22573e3d4499ad0e6da97ec6e | 2941 |
| company-wiki-getting-started | 1.27 | 1.29 | deb43f3f3c424b3882ddab7e958145defe82c46ea76726a692b6e7727b5477f3 | 3452 |
| company-wiki-getting-started | 1.30 | 1.30.1 | e792fd6eb7e8f10423db84d0f7aeee686583832a3f7f344a0827fca392c64ead | 3438 |
| wiki-proposal-format | 1.20 | 1.23.2 | ebb24272a3d0ccc90aa751fb8b6b41e2b366842073a17745e98b7690e044c7ab | 2050 |
| wiki-proposal-format | 1.24 | 1.29 | 0eed96d6f2bb62091f81289b704202d073c9a6ef0dd1e849fc9a25f8d1b7b286 | 2415 |
| wiki-proposal-format | 1.30 | 1.30.1 | f17c19f7be77abb7f1df34d1ef7b45577c6646f288ab9c177db8db7837e4a452 | 3129 |
| wiki-untrusted-inbound | 1.20 | 1.29 | 755c19ee4e4325a1d4ed34f45397315e9d6c1076e236de2c22d970cb30760184 | 707 |
| wiki-untrusted-inbound | 1.30 | 1.30.1 | 0bdcf4edbe33df547f5329e9b0d646346b4b9be2d808f568ee37b554206fc22a | 705 |
| realestate-3d-listing-to-model | 1.28 | 1.28 | 510e6dff418daf17653db8b21bd3b1aab7a4ddd38d640e755fc6da629ff7e781 | 17225 |
| realestate-3d-listing-to-model | 1.29 | 1.30.1 | 65fd58f3b75e5d1c655759240a9bce75ce0b581c20a6a05302066e306e931c46 | 17387 |
| realestate-3d-walkthrough-measurements | 1.28 | 1.30.1 | 763921e5777da5424e865724265e5046435b616709a9ec93e9f800d60c8fd5b2 | 6471 |
| realestate-3d-getting-started | 1.28 | 1.30.1 | da50f6a6693b51cb1aef87d42d4e6f2f8747fd270a42763a916c139b054e8297 | 489 |
| realestate-3d-tel-aviv-building-file | 1.29 | 1.30.1 | 4bd23bf3c595464c4af024aea92ae2a6181121bf24e7c78d5a0bbe4ee3dfadd1 | 3437 |
| bundle-update-check | 1.24 | 1.24 | 617059604275c3203ebd87985dece0b86b62002082a08008d2a900856abf3761 | 11570 |
| bundle-update-check | 1.25 | 1.25 | 29421507829fa2856a5d05be1aeb24c95947d97674b83a05850e8897cf11752b | 11570 |
| bundle-update-check | 1.26 | 1.26 | 999a82b9843809e45ff1d8b4e7857e8d7f0066aaf66dd69c86aeaebaa2cfea5c | 11634 |
| bundle-update-check | 1.27 | 1.27 | d0be2768d3009d40cef423c2b478edf742f0af32cb8a2e310501b936c49043d5 | 11634 |
| bundle-update-check | 1.28 | 1.28 | 6543be19ab0f34cd2b43aef31097ff51ad1e714430de85c5af413c181a0b5d0b | 12140 |
| bundle-update-check | 1.29 | 1.29 | 3a27f0a20c32de36dddec60d1fe4aade2421de60623e48b76065dcf2c07a3539 | 12318 |
| bundle-update-check | 1.30 | 1.30 | 3b0dcf754dabab7de003cc075a0ab6b5120caa4705d081f15fbdaeb626d4eaa7 | 12319 |
