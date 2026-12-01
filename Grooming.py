import streamlit as st
import pandas as pd
import altair as alt
from PIL import Image

st.set_page_config(
    page_title="Men's Grooming in South Korea",
    page_icon="🧴",
    layout="wide",
)


@st.cache_data
def load_data(filename):
    """Load an Excel file used by the original project."""
    return pd.read_excel(filename)


def translate_categories(series, mapping):
    def translate(value):
        if pd.isna(value):
            return value
        text = str(value)
        for korean, english in sorted(mapping.items(), key=lambda item: len(item[0]), reverse=True):
            if korean in text:
                return english
        return text

    return series.map(translate)


COUNTRY_MAP = {
    "독일": "Germany",
    "미국": "United States",
    "브라질": "Brazil",
    "아르헨티나": "Argentina",
    "이탈리아": "Italy",
    "일본": "Japan",
    "한국": "South Korea",
    "중국": "China",
}

GROOMING_METHOD_MAP = {
    "피부관리": "Skincare",
    "눈썹관리": "Eyebrow grooming",
    "체모관리": "Body-hair grooming",
    "손톱/발톱": "Nail care",
    "성형수술": "Cosmetic procedures",
}

FACTOR_MAP = {
    "대인 관계 유지": "Maintaining relationships",
    "대인관계 유지": "Maintaining relationships",
    "자기만족": "Personal satisfaction",
    "자신감 획득": "Gaining confidence",
}

PRODUCT_ITEM_MAP = {
    "폼클렌저": "Foam cleanser",
    "비누": "Soap",
    "필링젤/스크럽": "Peeling gel / scrub",
    "색조 클렌징 제품": "Makeup remover",
    "로션": "Lotion",
    "스킨": "Toner",
    "올인원 제품": "All-in-one product",
    "자외선 차단 제품": "Sunscreen",
    "에센스": "Essence",
    "마스크팩": "Sheet mask",
    "립밤": "Lip balm",
    "크림": "Cream",
    "미스트": "Facial mist",
    "아이크림": "Eye cream",
    "BB크림/CC크림": "BB / CC cream",
    "파운데이션": "Foundation / cushion",
    "컬러 립밤/립틴트": "Tinted lip balm / lip tint",
    "아이브로우": "Eyebrow product",
    "아이라이너": "Eyeliner",
}

PRODUCT_TYPE_MAP = {
    "기초 화장품": "Skincare",
    "색조 화장품": "Color cosmetics",
    "클렌징 제품": "Cleansing",
}


st.title("Men's Grooming in South Korea")
st.header("Market Growth, Online Attitudes, and Marketing Language")
st.divider()

st.markdown(
    """
**Team Project**

**Data Journalism Team 11:** Ga Yeon Kim, Mingyu Ahn, and Jin Jang  

**My Role:** I was responsible for planning the overall research workflow, conducting sentiment analysis, and writing the final report.
"""
)

st.divider()
)

st.subheader("Overview")
st.write(
    """
Men's beauty and self-care have become increasingly visible in South Korea through skincare,
makeup, fashion, hair, and fitness content. This project asks three questions: How did the selected
indicators of the men's beauty market change over time? How was men's appearance management
discussed on selected online platforms? What language did brands and consumers use to describe
desirable products?

The project combines public statistics with web-scraped social-media posts, YouTube comments,
Coupang product descriptions, and consumer reviews. Its findings describe the selected datasets;
they should not be read as representative of all Korean men or all Korean consumers.
"""
)

st.info(
    """
**Contents**

1. **Background**
   - What does *geurumingjok* mean?
   - Social and cultural context
   - Survey indicators
2. **Market and Platform Analysis**
   - Market growth
   - Social-media visibility
   - Online discussions
   - Product marketing and consumer reviews
3. **Conclusion and Limitations**
""",
    icon="ℹ️",
)
st.markdown("***")


# -----------------------------------------------------------------------------
# 1. BACKGROUND
# -----------------------------------------------------------------------------

st.header("1. Background")

st.markdown(
    """
##### What does *geurumingjok* mean?

In South Korea, **그루밍족 (*geurumingjok*)** is a media term for men who treat appearance as a
form of personal competitiveness and invest time and money in self-care. The term combines the
English word *grooming* with the Korean suffix *-jok*, meaning a group or social type. The English
word *groom* originally referred to caring for and brushing horses.
"""
)

st.markdown(
    """
##### When did the term appear?

The term appears to have entered Korean media usage around **2007**.
"""
)
with st.expander("View the source timeline"):
    st.write(
        """
- **Before 2007:** No usage was found in the Korea University corpus tool or the Naver database
  searches conducted for the original project.
- **2007:** *The Korea Economic Daily* published an August 15 article titled
  “The Era of Men's Fashion: The Rise of the ‘Grooming Tribe.’”
- **2008:** The term was added to *The Korea Economic Daily*'s dictionary of economic terms.
- **2022:** The term was widely used across news and broadcast media.
"""
    )

st.markdown(
    """
##### How was the term used in one online-community sample?

We searched DC Inside posts containing the keyword **그루밍족** and applied the sentiment method
used in the original project. In this sample of **343 posts**, 82.2% were classified as negative and
17.8% as positive. This result describes one platform-specific keyword sample; it is not a measure
of national public opinion.

###### Sentiment classification of posts containing “그루밍족”
"""
)
source1 = pd.DataFrame(
    {"Classification": ["Positive", "Negative"], "Share (%)": [17.8, 82.2]}
)
pie1 = (
    alt.Chart(source1)
    .mark_arc(innerRadius=50)
    .encode(
        theta=alt.Theta(field="Share (%)", type="quantitative"),
        color=alt.Color(field="Classification", type="nominal"),
        tooltip=["Classification", "Share (%)"],
    )
)
st.altair_chart(pie1, use_container_width=True)
st.caption(
    "**Figure 1.** Source: DC Inside gallery keyword search for ‘그루밍족’; n=343."
)

st.write("")

st.markdown(
    """
##### Possible social and cultural context

###### 1. The social importance of appearance

The original project treated the salience of appearance in South Korea as one possible context for
the growth of men's grooming. The chart below compares reported annual cosmetic-procedure rates
across selected countries. It is presented as contextual evidence only; the comparison does not by
itself establish why the men's beauty market expanded.

###### Annual cosmetic procedures per 1,000 people
"""
)
surgery_data = load_data("data/인구 천 명당 연간 성형수술 건수.xlsx").rename(
    columns={"국가": "Country", "number": "Procedures per 1,000"}
)
surgery_data["Country"] = surgery_data["Country"].replace(COUNTRY_MAP)
surgery_chart = (
    alt.Chart(surgery_data)
    .mark_bar()
    .encode(
        x=alt.X("Country:N", sort="-y", title="Country"),
        y=alt.Y("Procedures per 1,000:Q", title="Annual procedures per 1,000 people"),
        tooltip=["Country", "Procedures per 1,000"],
    )
    .properties(height=500)
)
st.altair_chart(surgery_chart, use_container_width=True)
st.caption("**Figure 2.** Source: ISAPS. Unit: procedures per 1,000 people.")

st.subheader("")

st.markdown(
    """
###### 2. K-pop and media visibility

K-pop and mass media have made male makeup and appearance management more visible. Younger
viewers who grew up seeing male performers wear makeup may encounter these practices as more
familiar than earlier generations did. Culture-norms theory and modeling theory provide conceptual
ways to understand how repeated media representations can shape perceived norms. However, this
project did **not** causally test whether K-pop or media exposure produced the observed market and
attitude changes.
"""
)

st.markdown(
    """
##### Survey indicators related to men's appearance management

According to Statistics Korea data cited in the original project, **92.6%** of surveyed men reported
some form of appearance management during the previous year, while 7.4% did not.

###### Appearance-management experience during the previous year
"""
)
source2 = pd.DataFrame(
    {"Response": ["Yes", "No"], "Share (%)": [92.6, 7.4]}
)
pie2 = (
    alt.Chart(source2)
    .mark_arc(innerRadius=50)
    .encode(
        theta=alt.Theta(field="Share (%)", type="quantitative"),
        color=alt.Color(field="Response", type="nominal"),
        tooltip=["Response", "Share (%)"],
    )
)
st.altair_chart(pie2, use_container_width=True)
st.caption("**Figure 3.** Source: Statistics Korea. Unit: percent.")

st.subheader("")
st.markdown(
    """
The *2022 Men's Grooming Trend Report* by OpenSurvey reported that 79.8% of respondents used
basic skincare products. Eyebrow grooming followed at 39.6%, body-hair grooming at 19.4%, nail
care at 18.9%, and cosmetic procedures at 7.6%.

###### Appearance-management methods
"""
)
how_data = load_data("data/남성 외모 관리 방법 (가로 막대그래프).xlsx").rename(
    columns={"Rate": "Share (%)", "Type": "Method"}
)
how_data["Method"] = translate_categories(how_data["Method"], GROOMING_METHOD_MAP)
how_chart = (
    alt.Chart(how_data)
    .mark_bar()
    .encode(
        x=alt.X("Share (%):Q", title="Share of respondents (%)"),
        y=alt.Y("Method:N", sort="-x", title="Method"),
        tooltip=["Method", "Share (%)"],
    )
    .properties(height=400)
)
st.altair_chart(how_chart, use_container_width=True)
st.caption(
    "**Figure 4.** Source: OpenSurvey, *2022 Men's Grooming Trend Report*. Unit: percent."
)

st.subheader("")
st.markdown(
    """
The leading reported motivations were **gaining confidence (78.8%)**, **personal satisfaction
(73.4%)**, and **maintaining relationships (67.8%)**.

###### Reported motivations for appearance management
"""
)
factor_data = load_data("data/남성 외모 관리 요인 (가로 막대그래프).xlsx").rename(
    columns={"Rate": "Share (%)", "Factor": "Motivation"}
)
factor_data["Motivation"] = translate_categories(factor_data["Motivation"], FACTOR_MAP)
factor_chart = (
    alt.Chart(factor_data)
    .mark_bar()
    .encode(
        x=alt.X("Share (%):Q", title="Share of respondents (%)"),
        y=alt.Y("Motivation:N", sort="-x", title="Motivation"),
        tooltip=["Motivation", "Share (%)"],
    )
    .properties(height=300)
)
st.altair_chart(factor_chart, use_container_width=True)
st.caption("**Figure 5.** Source: Statistics Korea. Unit: percent.")

st.subheader("")
st.markdown(
    """
The product-use data include cleansing, skincare, and color-cosmetic items. Excluding basic staples
such as facial cleanser, lotion, and toner, more than half of respondents reported using all-in-one
products, sunscreen, essence, or sheet masks. BB/CC cream was the most commonly reported color
cosmetic at 23.2%. Respondents used an average of 7.7 grooming products.

###### Product-use experience
"""
)
exp_data = load_data("data/제품 사용 경험 (가로 막대그래프).xlsx").rename(
    columns={"percentage": "Share (%)", "item": "Product", "Type": "Category"}
)
exp_data["Product"] = translate_categories(exp_data["Product"], PRODUCT_ITEM_MAP)
exp_data["Category"] = translate_categories(exp_data["Category"], PRODUCT_TYPE_MAP)
exp_chart = (
    alt.Chart(exp_data)
    .mark_bar()
    .encode(
        x=alt.X("Share (%):Q", title="Share of respondents (%)"),
        y=alt.Y("Product:N", sort="-x", title="Product"),
        color=alt.Color("Category:N", title="Category"),
        tooltip=["Product", "Category", "Share (%)"],
    )
    .properties(height=600)
)
st.altair_chart(exp_chart, use_container_width=True)
st.caption(
    "**Figure 6.** Source: OpenSurvey, *2022 Men's Grooming Trend Report*. Unit: percent."
)
st.markdown("***")


# -----------------------------------------------------------------------------
# 2. MARKET AND PLATFORM ANALYSIS
# -----------------------------------------------------------------------------

st.header("2. Market and Platform Analysis")

st.markdown(
    """
##### Growth in South Korea's men's cosmetics market

The Euromonitor series used in the original project shows sustained growth in South Korea's men's
cosmetics market through 2021. The market exceeded **KRW 1.4 trillion in 2020** in this dataset.

###### South Korean men's cosmetics market size
"""
)
kor_data = load_data("data/국내 남성 화장품 시장 규모 (선그래프).xlsx").rename(
    columns={"year": "Year", "amount": "Market size (KRW 100 million)"}
)
kor_data["Year"] = kor_data["Year"].astype(str)
st.line_chart(
    kor_data,
    x="Year",
    y="Market size (KRW 100 million)",
    height=500,
)
st.caption("**Figure 7.** Source: Euromonitor. Unit: KRW 100 million.")

if st.button("View selected international market trends"):
    st.markdown(
        """
###### Selected international men's grooming markets

The charts compare the market-size series used in the original project for the United States,
Brazil, Japan, and China.
"""
    )
    col1, col2 = st.columns(2)
    with col1:
        world_data1 = load_data("data/아메리카.xlsx").rename(
            columns={"year": "Year", "브라질": "Brazil", "미국": "United States"}
        )
        world_data1["Year"] = world_data1["Year"].astype(str)
        st.line_chart(
            world_data1,
            x="Year",
            y=["Brazil", "United States"],
            height=500,
        )
        st.caption("**Figure 8.** Source: Euromonitor. Unit: USD million.")
    with col2:
        world_data2 = load_data("data/동아시아.xlsx").rename(
            columns={"year": "Year", "일본": "Japan", "중국": "China"}
        )
        world_data2["Year"] = world_data2["Year"].astype(str)
        st.line_chart(
            world_data2,
            x="Year",
            y=["Japan", "China"],
            height=500,
        )
        st.caption("**Figure 9.** Source: Euromonitor. Unit: USD million.")

st.subheader("")

st.markdown(
    """
##### Visibility of men's grooming content on social media

We examined four selected YouTube channels representing fashion, hair, fitness, and makeup:
**Kkang Stylist (깡스타일리스트; fashion), Kiu (기우쌤; hair), Malwang TV (말왕TV; fitness), and Leo J (레오제이; makeup)**. Subscriber counts
rose across all four selected channels, with particularly rapid growth between 2019 and 2022.
These cases show increasing visibility for this content within the selected channels; they are not a
direct measure of nationwide interest.

###### Subscriber trends for selected YouTube channels
"""
)
youtube_data = load_data("data/youtuber.xlsx").rename(
    columns={
        "date": "Year",
        "화장": "Makeup",
        "헤어": "Hair",
        "패션": "Fashion",
        "헬스": "Fitness",
    }
)
youtube_data["Year"] = youtube_data["Year"].astype(str)
st.line_chart(
    youtube_data,
    x="Year",
    y=["Makeup", "Hair", "Fashion", "Fitness"],
    height=500,
)
st.caption(
    "**Figure 10.** Sources: Social Blade and related news coverage cited in the original project. "
    "Unit: subscribers."
)

st.subheader("")

st.markdown(
    """
We also scraped annual Twitter mentions using Korean search terms equivalent to
**man + (makeup OR appearance management OR self-care)**. Under the search conditions and data
available to the original project, no matching posts were found before 2009. Mention counts rose
over time but fluctuated, reaching their highest point in 2018. This pattern indicates increasing
visibility in the collected Twitter data, not a population-level measure of public interest.

###### Annual Twitter mentions of selected men's grooming keywords
"""
)
tweet_data = load_data("data/tweet.xlsx").rename(
    columns={"date": "Year", "tweet": "Mentions"}
)
tweet_data["Year"] = tweet_data["Year"].astype(str)
st.line_chart(tweet_data, x="Year", y="Mentions", height=500)
st.caption("**Figure 11.** Source: Twitter keyword-search dataset. Unit: posts.")

st.subheader("")

st.markdown(
    """
##### Online attitudes: a YouTube comment case study

To examine supportive and hostile language surrounding men wearing makeup, we scraped comments
from the PRAN video **“화장하는 남자, 그게 뭐 어때서?”** (“Men Wearing Makeup—What's Wrong
With That?”). The original project used Kakao's **PORORO** model to classify comments as positive
or negative, then generated word clouds for the two groups.

In the positive-classified group, recurring terms included **편견 (prejudice), 차별
(discrimination), 관리 (self-care),** and **고정관념 (stereotype)**. In the negative-classified
group, recurring terms included **게이 (gay), 극혐 (extreme disgust),** and **혐오 (hatred)**.
These word clouds summarize token frequency; they do not preserve complete sentence context or
validate every automated sentiment label.

###### Positive- and negative-classified YouTube comments
"""
)
col3, col4 = st.columns(2)
with col3:
    image1 = Image.open("img/youtube_positive_wordcloud.png")
    st.image(image1, caption="Figure 1. Word cloud for comments classified as positive")
    st.caption(
        "Source: PRAN, ‘화장하는 남자, 그게 뭐 어때서?’ Positive-classified comments: n=500."
    )
with col4:
    image2 = Image.open("img/youtube_negative_wordcloud.png")
    st.image(image2, caption="Figure 2. Word cloud for comments classified as negative")
    st.caption(
        "Source: PRAN, ‘화장하는 남자, 그게 뭐 어때서?’ Negative-classified comments: n=150."
    )

st.subheader("")

st.markdown(
    """
###### Comparing discussions on DC Inside and Twitter

The original project compared a DC Inside sample with a Twitter sample. Demographic data used at
the time indicated that 79% of DC Inside app users were men, while 63.8% of Twitter app users were
women. We did **not** verify the gender of individual post authors. The analysis therefore compares
**platform-level discourse**, not male and female opinions directly.
"""
)
st.caption(
    "Platform demographic figures were taken from 2022 Dighty data cited in the original project. "
    "Platform composition does not establish the identity of individual authors or make either sample nationally representative."
)
st.markdown(
    """
We scraped posts containing men's appearance-management keywords, extracted adjectives, and
visualized frequently occurring terms as word clouds.

###### Word clouds from DC Inside and Twitter samples
"""
)
col5, col6 = st.columns(2)
with col5:
    image3 = Image.open("img/dc wordcloud.png")
    st.image(image3, caption="Figure 3. DC Inside word cloud")
    st.caption(
        "Source: DC Inside search results for ‘남자 관리’ (men's appearance management), sorted by relevance; n=1,000."
    )
with col6:
    image4 = Image.open("img/twitter wordcloud.png")
    st.image(image4, caption="Figure 4. Twitter word cloud")
    st.caption(
        "Source: Twitter search results for 남자 + (화장 OR 외모 관리 OR 자기 관리); n=2,000."
    )

st.markdown(
    """
Across both samples, positive-sounding adjectives such as **좋다 (good), 좋아하다 (like),
잘생기다 (handsome), 중요하다 (important), 필요하다 (necessary),** and **예쁘다 (pretty)**
appeared alongside negative terms such as **싫다 / 싫어하다 (dislike)**. Positive-sounding
adjectives appeared in a wider variety and at higher frequency in the extracted-token results.
Because word clouds remove sentence context, this pattern should be treated as exploratory rather
than as a direct sentiment estimate.
"""
)
st.markdown(
    """
In the DC Inside sample, **적당하다 (moderate)** and **깔끔하다 (neat)** were prominent. This
suggests that moderation and neatness were recurring themes in the sampled discussion. Terms such
as **철저하다 (thorough), 꾸준하다 (consistent),** and **당연하다 (natural or taken for granted)**
also appeared, while **필요없다 (unnecessary), 어렵다 (difficult), 힘들다 (burdensome),** and
**이상하다 (strange)** reflected skepticism or resistance.
"""
)
st.markdown(
    """
In the Twitter sample, **당연하다 (natural or expected)** and **신기하다 (novel or surprising)**
were notable. These terms may reflect different reactions to the growing visibility of men's
appearance management, but the word cloud alone cannot identify who held each view. The extracted
form **야하다** was likely a morphological-analysis error produced from phrases containing
**해야 하다** (“have to do”), illustrating the limits of token-based analysis.
"""
)

st.subheader("")

st.markdown(
    """
##### Marketing language for men's beauty products on Coupang

The platform analysis repeatedly surfaced themes of convenience, moderation, and natural-looking
results. We therefore examined whether similar language appeared in product marketing on Coupang.
The analysis covers products listed in the **men's skincare** and **men's makeup** categories.
"""
)
st.caption(
    "Coupang was selected because the original project cited 2021 Dighty data showing broad app "
    "installation across age groups and a survey by the Daehaknaeil 20s Research Institute (대학내일20대연구소) identifying "
    "it as a preferred general online retailer among younger consumers."
)

st.markdown("###### Marketing language in skincare and makeup listings")
col7, col8 = st.columns(2)
with col7:
    image5 = Image.open("img/skincare wordcloud.png")
    st.image(image5, caption="Figure 5. Men's skincare product-name word cloud")
    st.caption(
        "Source: Coupang. Sample: Product names of the 120 selected top-selling men's skincare products."
    )
    st.caption(
        "Selected translations: 올인원 = all-in-one; 세트 = set; 모이스처 = moisture; 크림 = cream."
    )
with col8:
    image6 = Image.open("img/makeup wordcloud.png")
    st.image(image6, caption="Figure 6. Men's makeup product-description word cloud")
    st.caption(
        "Source: Coupang. Sample: Description text from the 15 selected top-selling men's makeup products."
    )
    st.caption(
        "Selected translations: 자연스럽다 = natural-looking; 가볍다 = lightweight; "
        "깔끔하다 = neat; 얇다 = thin/light; 촉촉하다 = moisturizing."
    )

st.markdown(
    """
For skincare, we scraped the names of 120 selected top-selling products and extracted nouns.
**올인원 (all-in-one)** and **세트 (set)** were among the most prominent terms, indicating that
brands frequently emphasized simplified routines and bundled products. **모이스처 (moisture)**
pointed to hydration as another recurring product benefit. These results describe marketing
language in the selected listings; they do not directly measure consumer motivation.
"""
)

st.markdown(
    """
For makeup, we selected 15 products and extracted text from image-based description pages using
OCR before analyzing adjectives. Frequently occurring terms included **자연스럽다
(natural-looking), 가볍다 (lightweight), 깔끔하다 (neat), 얇다 (thin/light),** and **촉촉하다
(moisturizing)**. The selected descriptions therefore framed makeup as subtle, comfortable, and
barely noticeable rather than highly transformative.
"""
)

st.subheader("")

st.markdown(
    """
We then analyzed reviews for five product types sold on Coupang—eyebrow products, tone-up cream,
cushion foundation, lip balm, and BB cream. Reviews rated four or five stars were treated as the
positive group, while one- or two-star reviews were treated as the negative group.
"""
)

st.markdown("###### High- and low-rated product reviews")
col9, col10 = st.columns(2)
with col9:
    image7 = Image.open("img/cosmetic_star45.png")
    st.image(image7, caption="Figure 7. Word cloud for four- and five-star reviews")
    st.caption(
        "Source: Coupang. Sample: Reviews from five selected top-selling men's makeup products."
    )
    st.caption(
        "Selected translations: 촉촉하다 = moisturizing; 자연스럽다 = natural-looking; "
        "편하다 = comfortable/easy; 적당하다 = moderate."
    )
with col10:
    image8 = Image.open("img/cosmetic_star12.png")
    st.image(image8, caption="Figure 8. Word cloud for one- and two-star reviews")
    st.caption(
        "Source: Coupang. Sample: Reviews from five selected top-selling men's makeup products."
    )
    st.caption(
        "Selected translations: 어둡다 = dark; 하얗다 = too white; 두껍다 = thick/heavy; "
        "붉다 = too red."
    )

st.markdown(
    """
In the selected four- and five-star reviews, terms related to **moisture, natural-looking results,
comfort,** and **moderation** appeared frequently. In the selected one- and two-star reviews,
complaints more often concerned products appearing **too dark, too white, too thick,** or **too
red**. The overlap between brand descriptions and favorable-review language suggests that subtle,
comfortable, and natural-looking results were recurring themes across the selected marketing and
review datasets. The analysis does not verify the gender of each reviewer.
"""
)

st.markdown("***")


# -----------------------------------------------------------------------------
# 3. CONCLUSION AND LIMITATIONS
# -----------------------------------------------------------------------------

st.header("3. Conclusion and Limitations")
st.markdown(
    """
Across the selected online posts, product descriptions, and consumer reviews, language related to
**naturalness, convenience, moderation,** and **moisture** appeared repeatedly. In the selected
Coupang listings, brands often presented men's beauty products as practical and subtle forms of
self-care. High-rated reviews used similar language, while low-rated reviews more often criticized
products for looking too heavy or visibly mismatched.

The project also found mixed online discourse. Supportive language framed restrictions on men's
makeup as prejudice or stereotyping, while hostile language included derogatory and homophobic
terms. Platform-level word clouds suggested recurring themes, but they did not preserve full
context or identify the demographic identity of each author.

##### What this project cannot establish

- The selected platforms, channels, products, and time periods do not represent all Korean men or
  all Korean consumers.
- Platform demographic profiles do not reveal the gender of individual authors.
- Automated sentiment labels, OCR, morphological analysis, and word clouds can introduce errors or
  remove context.
- Parallel growth in market size, social-media visibility, or other social indicators does not
  establish causation.
- The data do not support a causal claim about why men's grooming expanded or a forecast that the
  market will necessarily continue to grow.
"""
)

st.caption(
    "This English portfolio edition preserves the original team's datasets and visual assets while "
    "revising the wording to distinguish observed patterns from broader causal claims. Korean words "
    "remain in the original word-cloud images; selected English translations are provided in the captions."
)
