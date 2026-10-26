# Labeled sentences for a binary classifier
# 1 = housing / real-estate market relevant (prices, rents, land, approvals,
#     infrastructure that affects property, supply, developer/buyer risk)
# 0 = not relevant (boilerplate, politics, culture, sports, generic news,
#     meta-commentary about the document)
#
# Section A: sentences taken from the Chilla/Manauli PDF
# Section B: extra synthetic sentences from other contexts (more variety)

# ---------------------------------------------------------------- A: PDF, relevant
pdf_relevant = [
    "Several developments in the past few months bear on property values and buyer risk here.",
    "The strongest confirmed positive is road infrastructure.",
    "The six-lane, access-controlled IT City–Kurali Expressway cost Rs 1,525 crore and gives signal-free connectivity between Mohali's IT City and Kurali.",
    "Its stated purpose is to ease pressure on Mohali Airport Road and streamline movement between Delhi, Haryana, Chandigarh, Punjab, HP and J&K.",
    "A trade report says the 31-kilometre greenfield highway opened to the public on December 22, 2025.",
    "The expressway is part of a wider Tricity Ring Road meant to divert non-local traffic away from Chandigarh, Mohali and Panchkula.",
    "IT City sits at the junction where the expressway starts, and Sectors 81/82 are on the same Airport Road side.",
    "Less through-traffic on Airport Road should help commute times.",
    "Whether that shows up in prices is not yet measurable; I found no rigorous study isolating the expressway's effect on rates.",
    "GMADA plans sectors like 81 and 82, runs land auctions, and approves land-use changes.",
    "On September 22–23, 2026, the ED searched the GMADA office for a second consecutive day, examining land acquisition, change-of-land-use approvals and financial concessions.",
    "By September 25, the ED alleged irregularities that could have caused a potential loss of nearly Rs 10,000 crore to GMADA and the Punjab government.",
    "Among the allegations, the agency said reserve prices of parts of GMADA's unsold land bank were reduced before auction.",
    "Slower approvals, auctions or dues settlements while officials are under scrutiny (a plausible risk, not a documented outcome).",
    "More attention to the paperwork on any plot or project, including land-use permission and dues status.",
    "Possible reputational drag on Mohali generally, though the probe centres on specific developers and decisions rather than on Sectors 81/82.",
    "A broker-blog report states that GMADA formally declared 20 real estate projects as defaulters based on records up to 31 May 2026, and that promoters with unpaid dues will get no fresh approvals.",
    "Checking whether a developer is on any defaulter list is now a sensible step before booking.",
    "Metro claims are common in local marketing, so be careful.",
    "The proposed Tricity Metro Phase 1 is a 77-km network with 31 km in Mohali and New Chandigarh.",
    "Another consultancy's August 2026 guide says the metro extension into Mohali and Zirakpur remains at the proposal or feasibility stage and is not yet a confirmed price driver.",
    "For Sectors 81/82, a metro is at best a long-horizon possibility, and the alignment through this specific belt is not something I could verify.",
    "Available data comes mostly from listing portals, so it reflects asking prices rather than registered transactions.",
    "One portal puts the average price in Sector 82 at about Rs 10,000 per sq ft against Rs 7,100 for Mohali overall.",
    "An older listing snapshot showed Rs 9,750 per sq ft for apartments in Sector 82, which suggests a modest rise.",
    "Citywide, another portal shows the average asking price at Rs 8,400 per sq ft in June 2026, slightly down from Rs 8,450 in March.",
    "The same source reports average rents down about 20% from the previous period.",
    "That is a notable drop and worth checking against local brokers, since portal rent data can be noisy.",
    "A broker-blog account of GMADA's March 2026 auction in Sector 68 says all seven residential plots sold.",
    "That suggests strong demand for planned-sector plots, though it is one auction in a different sector.",
    "The overall picture is stable-to-firm asking prices, with rental yields possibly softening.",
    "I found no reliable Sector 81 or Chilla-specific price series.",
    "Residents of Sector 81, the Sector 82 industrial area, and villages including Chilla and Manauli faced roads that end abruptly.",
    "A Chilla resident argued that joining one road to the Kharar–Landran road near Saneta would reduce Airport Road traffic and make the villages more accessible.",
    "I did not find confirmation that this link has been built, so it remains an open item.",
    "GMADA acquired land in Chilla and neighbouring villages for the Knowledge City project at Sector 81 in 2004, and compensation was litigated for years.",
    "A court in 2015 ordered GMADA's bank account attached over unpaid dues.",
    "That is old news, but it illustrates why acquisition history matters when checking any parcel in or near these villages.",
    "The area's long-term case rests on Knowledge City, where IISER Mohali sits alongside INST, CIAB and NABI, and on the IT City side.",
    "One promotional guide claims 50+ technology companies in Sector 82 alone.",
    "Steady institutional demand (students, faculty, researchers, IT staff) does support rental demand, but it is a slow-moving factor rather than a news event.",
    "Confirm the land-use permission and any pending GMADA dues on the specific plot or project.",
    "Check RERA registration and the developer's dues status with GMADA.",
    "Compare actual registered sale prices, not just portal asking prices.",
    "Treat metro-based price claims as speculative until a funded, sanctioned timeline appears.",
    "Watch how the ED case develops over the next few months, since its effect on approvals and auctions is the biggest open variable.",
    "The stretch around Chilla, Manauli, Sector 81 and Sector 82 has an unusual mix of villages with older land-ownership histories, a research and education cluster, and an IT and industrial belt.",
    "Stable to firm asking prices are neutral to mildly positive for the market.",
    "How that affects day-to-day upkeep around Sectors 81/82 is not yet visible.",
]

# ---------------------------------------------------------------- A: PDF, not relevant
pdf_irrelevant = [
    "Chilla, Manauli, Sectors 81 and 82: What Recent News Means for Real Estate",
    "Compiled September 29, 2026 from news reports and listing portals.",
    "Informational only; not financial or legal advice.",
    "This post separates confirmed facts from projections.",
    "Some are clearly positive, some are unresolved, and one is a live enforcement action.",
    "Reports differ on the timeline.",
    "The formal inauguration came with the PM's July 17, 2026 visit.",
    "Both dates are probably accurate, one for public use and one for ceremony.",
    "The Tribune notes the operation has become a flashpoint between the Punjab government and the central agency, so the political framing is contested.",
    "These are allegations from an investigating agency, not court findings.",
    "Earlier in the year, the ED arrested Suntec City promoter Ajay Sehgal in May 2026 in a related money-laundering case.",
    "Treat this with some caution since it comes from a commercial site, but it is consistent with the general tightening.",
    "I could not find a primary government source confirming a sanction, funding or construction date, so the sources conflict.",
    "Not everything here is a headline.",
    "A Tribune report (December 2023, so older) was published on the village roads.",
    "Mohali held municipal elections on 26 May 2026, and the corporation has a new mayor.",
    "I could not verify that figure independently, so read it as marketing.",
    "I'm not a financial advisor, so treat this as information rather than a recommendation.",
    "If you're weighing a purchase in this belt, the reporting suggests these checks.",
    "A note on sourcing: much of the data above comes from broker and portal sites, which have a commercial interest in optimism.",
    "Where I could, I relied on Tribune and agency-based reports, and I've flagged the weaker sources.",
    "Summary: what looks solid and what doesn't.",
    "The ED probe is ongoing and the allegations have not been tested in court.",
    "The Zirakpur–Panchkula bypass lies further away, so its effect here would be indirect.",
    "The 30-km Ambala-side package was 75% complete when the Kurali stretch opened.",
    "A farmers' protest at the toll plaza over an access point was resolved.",
]

# ---------------------------------------------------------------- B: extra, relevant
extra_relevant = [
    "The new highway is expected to reduce travel time to the city.",
    "The authority delayed land-use approvals for several projects.",
    "Rents in the area have softened over the past year.",
    "Apartment prices rose 6% year on year in the northern suburbs.",
    "The developer handed over possession of 400 flats ahead of schedule.",
    "Home loan interest rates were cut by 25 basis points, boosting buyer demand.",
    "Unsold inventory in the city fell to its lowest level in three years.",
    "The metro line extension is likely to lift property values near the new stations.",
    "Builders have launched 12 new residential projects this quarter.",
    "Circle rates for residential plots were revised upward by the state government.",
    "RERA registration is mandatory for all projects above 500 square metres.",
    "The stamp duty on property registration was reduced for first-time buyers.",
    "Rental yields in the IT corridor average around 3 percent.",
    "Plot prices near the airport have doubled in five years.",
    "The authority will auction 40 commercial sites next month at a higher reserve price.",
    "Buyers are wary of projects with pending environmental clearances.",
    "Demand for 3 BHK apartments has outpaced new supply in the suburbs.",
    "The builder was blacklisted for failing to pay dues on allotted land.",
    "Construction costs have increased because of higher steel and cement prices.",
    "Co-working and office leasing in the business park has picked up, supporting nearby residential demand.",
    "A new flyover will cut commute times and open up peripheral sectors for housing.",
    "Property registrations in the district rose 12% compared with last year.",
    "The land acquisition dispute has left several plots without clear title.",
    "Investors are shifting from ready-to-move flats to under-construction projects with payment plans.",
    "The master plan reserves 30% of the sector for residential development.",
    "Landlords are asking for higher security deposits as demand for rentals rises.",
    "Affordable housing launches fell sharply as developers focused on luxury units.",
    "The change of land use was approved, allowing a mixed-use township on the site.",
    "Price per square foot in the sector now exceeds the city average.",
    "Delays in occupancy certificates are stalling handovers of completed buildings.",
]

# ---------------------------------------------------------------- B: extra, not relevant
extra_irrelevant = [
    "The council held its annual cultural festival.",
    "The cricket team won the regional tournament.",
    "The school announced its summer holiday schedule.",
    "The chief minister inaugurated a new sports stadium on Sunday.",
    "Heavy rain is forecast across the region over the weekend.",
    "The film festival opens with a screening of a restored classic.",
    "Local farmers protested over the price of wheat at the procurement centre.",
    "The university will hold its convocation ceremony in December.",
    "A new restaurant serving regional cuisine opened in the market.",
    "The hospital organised a free eye-checkup camp for senior citizens.",
    "The prime minister addressed a rally and criticised the opposition.",
    "Researchers published a study on zebrafish fin regeneration.",
    "The singer announced a nationwide concert tour next spring.",
    "Police arrested two men in connection with a vehicle theft.",
    "The state announced a new scholarship scheme for students.",
    "Temperatures dropped sharply as winter set in.",
    "The football club signed a midfielder on a three-year contract.",
    "Voters will go to the polls next month to elect the district council.",
    "The author's latest novel explores themes of migration and memory.",
    "Please read the instructions carefully before starting the exam.",
    "The museum extended its opening hours during the festival season.",
    "A short circuit was blamed for the fire at the warehouse.",
    "The company's quarterly smartphone sales exceeded analyst expectations.",
    "The airline added two new international routes this winter.",
    "Doctors recommend regular exercise and a balanced diet.",
    "The committee will meet again on Thursday to discuss the agenda.",
    "Thanks for reading, and please subscribe to our newsletter.",
    "The actor won the best performance award for his role in the drama.",
    "The vaccination drive covered over two million children.",
    "The river festival drew thousands of visitors to the ghats.",
]

# ---------------------------------------------------------------- combined
training_sentences = (
    pdf_relevant + extra_relevant + pdf_irrelevant + extra_irrelevant
)
training_labels = (
    [1] * len(pdf_relevant)
    + [1] * len(extra_relevant)
    + [0] * len(pdf_irrelevant)
    + [0] * len(extra_irrelevant)
)

if __name__ == "__main__":
    print(len(training_sentences), "sentences;",
          sum(training_labels), "relevant,",
          len(training_labels) - sum(training_labels), "not relevant")
