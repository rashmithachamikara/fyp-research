         _\|/_
         (o o)
 +----oOO-{_}-OOo-------------------+
 |Author: Manolis Pitsikalis        |
 |email: manospits@iit.demokritos.gr|
 +----------------------------------+

Dataset info:
 The dataset includes 3970370 durative maritime activities, recognised
 using RTEC (https://github.com/aartikis/RTEC) with input, transmitted
 AIS messages over a period of six months from 5055 vessels around the
 port of Brest, France. For more information see the paper "Composite 
 Event Recognition for Maritime Monitoring" by Manos Pitsikalis et. al.

Included files:
 -- ./CEs/recognised_CEs.csv : recognised activities in a txt file,
    with field separator '|'. The columns of the file are described
    as follows.
    For a recognised interval [T_start,T_end) of a fluent:

      fluent_name(MMSI,Argument)=Value

    (Argument is optional) there is a row with these columns

      FluentName|MMSI|Argument|Value|T_start|T_end

    In case a fluent does not have an `Argument' the corresponding field
    has a space ' '.

 -- ./sql-db/ Folder contains a series of scripts to load the
    dataset in a PostgreSQL database.

    The database name is by default "maritime_ces" and has a 
    table called "ces" where the complex events detected are kept.

    In order to load the recognised activities into the database first
    you have to change <PATH-TO-DATA> in file "load_ce_data.sql" with
    your path to the data file (Note that you may have to check that
    PostgreSQL has the rights to read the file).

    Then open a terminal in the ./sql-db/ folder and run the script

    ./load.sh

Recognised activities (fluents):

--withinArea(Vessel,AreaType)=true
   A Vessel is inside an area of type AreaType.
   AreaType={fishing,natura,nearCoast,nearPorts}

--gap(Vessel)=Status
   A Vessel has a communication gap near ports or far from ports.
   Status={nearPorts,farFromPorts}

--stopped(Vessel)=Status
   A Vessel is stopped near port or far from ports.
   Status={nearPorts,farFromPorts}

--lowSpeed(Vessel)=true
  A vessel moves with low speed.

--changingSpeed(Vessel)=true
  A vessel changes speed.

--movingSpeed(Vessel)=SpeedStatus
  A vessel is moving with speed relative to its type.
  SpeedStatus={below,normal,above}

--underWay(Vessel)=true
  A Vessel is under way.

--highSpeedNC(Vessel)=true
  A Vessel has speed greater than 5 knots within 300 meters
  from coast.

--anchoredOrMoored(Vessel)=true
  A vessel is anchored or moored.

--loitering(Vessel)=true
  A Vessel is loitering.

--pilotBoarding(Vessel1,Vessel2)=true
  A pilot boarding operation takes place between Vessel1 and
  Vessel2.

--sarMovement(Vessel)=true
  A sar Vessel moves with characteristics of a sar operation.

--sarSpeed(Vessel)=true
  A sar Vessel has speed coinciding with speed required for a
  sar operation.

--sar(Vessel)=true
  A sar Vessel is engaged in a sar operation.

--rendezVous(Vessel1,Vessel2)=true
  Vessels Vessel1, Vessel2 are engaged in a rendez-vous
  (i.e., transhipment).

--trawlingMovement(Vessel)=true
  A fishing Vessel moves with characteristics of a Vessel
  engaged trawling.

--trawlSpeed(Vessel)=true
  A fishing Vessel has speed coinciding with speed required
  for trawling.

--trawling(Vessel)=true
  A fishing vessel is trawling.

--tuggingSpeed(Vessel)=true
  A Vessel has speed coinciding with speed of a vessel
  involved in a tugging operation.

--tugging(Vessel1,Vessel2)=true
  Vessels Vessel1, Vessel2 are involved in a tugging
  operation.



