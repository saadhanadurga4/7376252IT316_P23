import pandas as pd
def matches_per_season(matches):
    return matches.groupby("year").size()

def toss_impact(matches):
    matches=matches.dropna(subset=["winner"])
    result=matches["toss_winner"]==matches["winner"]
    return result.mean()

def decision_results(matches):
    matches=matches.dropna(subset=["winner"]).copy()
    matches["toss_won"]=matches["toss_winner"]==matches["winner"]
    return matches.groupby("toss_decision")["toss_won"].mean()

def top_scorers(matches,deliveries):
    data=deliveries.merge(matches[["match_id","year"]],on="match_id")
    result=data.groupby(["year","batter"])["batsman_runs"].sum().reset_index()
    result=result.rename(columns={"batsman_runs":"runs"})
    result=result.sort_values(["year","runs"],ascending=[True,False])
    result=result.drop_duplicates(subset=["year"])
    return result[["year","batter","runs"]]

def venue_scores(matches,deliveries,min_matches=20):
    first=deliveries[deliveries["inning"]==1]
    totals=first.groupby("match_id")["total_runs"].sum().reset_index()
    data=totals.merge(matches[["match_id","venue"]],on="match_id")
    result=data.groupby("venue")["total_runs"].agg(["count","mean"])
    result=result.rename(columns={"count":"matches","mean":"avg_score"})
    result=result[result["matches"]>=min_matches]
    return result.sort_values("avg_score",ascending=False)

def team_win_rates(matches):
    matches=matches.dropna(subset=["winner"])
    data=matches.melt(id_vars=["match_id","winner"],value_vars=["team1","team2"],value_name="team")
    data["won"]=data["team"]==data["winner"]
    result=data.groupby("team").agg(played=("match_id","size"),won=("won","sum"))
    result["win_rate"]=result["won"]/result["played"]
    return result.sort_values("win_rate",ascending=False)

def strike_rates(deliveries,min_balls=500):
    data=deliveries[deliveries["extras_type"]!="wides"]
    result=data.groupby("batter").agg(runs=("batsman_runs","sum"),balls=("batter","size"))
    result=result[result["balls"]>=min_balls]
    result["strike_rate"]=100*result["runs"]/result["balls"]
    return result.sort_values("strike_rate",ascending=False)

def phase_table(matches,deliveries):
    data=deliveries.merge(matches[["match_id","year"]],on="match_id")
    def get_phase(over):
        if over<=5:
            return "powerplay"
        elif over<=14:
            return "middle"
        else:
            return "death"
    data["phase"]=data["over"].apply(get_phase)
    result=data.pivot_table(index="year",columns="phase",values="total_runs",aggfunc="mean")
    return result[["powerplay","middle","death"]]
